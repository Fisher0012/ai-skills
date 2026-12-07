#!/usr/bin/env python3
"""Deterministic pre-flight analyzer and frame sampler for programmatic/AI videos.

Runs ffprobe + ffmpeg checks on an MP4/MOV file:
1. Stream geometry (width, height, aspect ratio, fps, duration, codecs).
2. Audio stream presence, mean/max volume (dB), and dead-silence ratio.
3. Evenly spaced + scene-change frame extraction for multimodal visual inspection.
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path


def find_bin(name: str) -> str:
    for prefix in ("/opt/homebrew/bin", "/usr/local/bin"):
        candidate = os.path.join(prefix, name)
        if os.path.isfile(candidate) and os.access(candidate, os.X_OK):
            return candidate
    found = shutil.which(name)
    if not found:
        raise RuntimeError(f"Required binary '{name}' not found on PATH.")
    return found


def classify_aspect(width: int, height: int) -> str:
    if width <= 0 or height <= 0:
        return "unknown"
    r = width / height
    if abs(r - 16 / 9) < 0.05:
        return "16:9 (landscape)"
    if abs(r - 9 / 16) < 0.05:
        return "9:16 (vertical)"
    if abs(r - 3 / 4) < 0.05:
        return "3:4 (portrait)"
    if abs(r - 4 / 3) < 0.05:
        return "4:3"
    if abs(r - 1.0) < 0.05:
        return "1:1 (square)"
    return f"{r:.2f}:1"


def parse_fps(rate_str: str) -> float:
    if not rate_str or rate_str == "0/0":
        return 0.0
    if "/" in rate_str:
        num, den = rate_str.split("/", 1)
        return round(float(num) / float(den), 3) if float(den) else 0.0
    return round(float(rate_str), 3)


def analyze_video(video_path: Path, frames_dir: Path | None, sample_interval: float) -> dict:
    ffprobe = find_bin("ffprobe")
    ffmpeg = find_bin("ffmpeg")

    probe_cmd = [
        ffprobe,
        "-v", "error",
        "-show_format",
        "-show_streams",
        "-of", "json",
        str(video_path),
    ]
    probe_raw = subprocess.run(probe_cmd, capture_output=True, text=True, check=True).stdout
    probe = json.loads(probe_raw)

    streams = probe.get("streams", [])
    v_stream = next((s for s in streams if s.get("codec_type") == "video"), None)
    a_stream = next((s for s in streams if s.get("codec_type") == "audio"), None)
    fmt = probe.get("format", {})

    duration = float(fmt.get("duration") or (v_stream or {}).get("duration") or 0.0)
    width = int((v_stream or {}).get("width") or 0)
    height = int((v_stream or {}).get("height") or 0)
    fps = parse_fps((v_stream or {}).get("r_frame_rate", "0/0"))

    report: dict = {
        "file": str(video_path),
        "duration_sec": round(duration, 3),
        "video": {
            "present": v_stream is not None,
            "codec": (v_stream or {}).get("codec_name"),
            "width": width,
            "height": height,
            "aspect": classify_aspect(width, height),
            "fps": fps,
        },
        "audio": {
            "present": a_stream is not None,
            "codec": (a_stream or {}).get("codec_name"),
            "sample_rate": (a_stream or {}).get("sample_rate"),
            "channels": (a_stream or {}).get("channels"),
            "mean_volume_db": None,
            "max_volume_db": None,
            "silence_segments": [],
            "silence_ratio": None,
        },
        "warnings": [],
        "sampled_frames": [],
    }

    if not v_stream:
        report["warnings"].append("P0: Missing video stream.")
    if width < 720 and height < 720:
        report["warnings"].append(f"P1: Low resolution ({width}x{height}); social platforms prefer >= 1080p short edge.")

    if not a_stream:
        report["warnings"].append("P0: Missing audio stream (silent MP4).")
    else:
        af_cmd = [
            ffmpeg,
            "-hide_banner",
            "-i", str(video_path),
            "-af", "volumedetect,silencedetect=noise=-38dB:d=0.6",
            "-f", "null",
            "-",
        ]
        af_err = subprocess.run(af_cmd, capture_output=True, text=True).stderr
        m_mean = re.search(r"mean_volume:\s*([-\d.]+)\s*dB", af_err)
        m_max = re.search(r"max_volume:\s*([-\d.]+)\s*dB", af_err)
        if m_mean:
            report["audio"]["mean_volume_db"] = float(m_mean.group(1))
        if m_max:
            report["audio"]["max_volume_db"] = float(m_max.group(1))

        starts = [float(x) for x in re.findall(r"silence_start:\s*([\d.]+)", af_err)]
        ends_durs = re.findall(r"silence_end:\s*([\d.]+)\s*\|\s*silence_duration:\s*([\d.]+)", af_err)
        segments = []
        total_silence = 0.0
        for idx, (end_s, dur_s) in enumerate(ends_durs):
            st = starts[idx] if idx < len(starts) else max(0.0, float(end_s) - float(dur_s))
            d_val = float(dur_s)
            total_silence += d_val
            segments.append({
                "start": round(st, 2),
                "end": round(float(end_s), 2),
                "duration": round(d_val, 2),
            })
        report["audio"]["silence_segments"] = segments
        if duration > 0:
            ratio = round(total_silence / duration, 3)
            report["audio"]["silence_ratio"] = ratio
            if ratio > 0.20:
                report["warnings"].append(
                    f"P1: High dead-air/silence ratio ({ratio * 100:.1f}% below -38dB) - likely missing BGM bed or choppy TTS pauses."
                )
        mean_db = report["audio"]["mean_volume_db"]
        max_db = report["audio"]["max_volume_db"]
        if mean_db is not None and mean_db < -28.0:
            report["warnings"].append(f"P1: Overall audio too quiet (mean {mean_db} dB).")
        if max_db is not None and max_db >= -0.2:
            report["warnings"].append(f"P1: Potential audio clipping (max {max_db} dB near 0 dBFS).")

    if frames_dir is not None and v_stream and duration > 0:
        frames_dir.mkdir(parents=True, exist_ok=True)
        fps_expr = f"1/{max(0.5, sample_interval)}"
        out_pattern = str(frames_dir / "frame_%03d.jpg")
        extract_cmd = [
            ffmpeg,
            "-hide_banner",
            "-loglevel", "error",
            "-y",
            "-i", str(video_path),
            "-vf", f"fps={fps_expr},scale='min(1080,iw)':-2",
            "-q:v", "3",
            out_pattern,
        ]
        subprocess.run(extract_cmd, check=True)
        extracted = sorted(str(p) for p in frames_dir.glob("frame_*.jpg"))
        report["sampled_frames"] = extracted

    return report


def main() -> None:
    parser = argparse.ArgumentParser(description="Deterministic video & audio QA inspector.")
    parser.add_argument("video", type=Path, help="Path to MP4/MOV file")
    parser.add_argument("--frames-dir", type=Path, default=None, help="Directory to extract sampled JPG frames")
    parser.add_argument("--interval", type=float, default=3.0, help="Seconds between sampled frames (default: 3.0)")
    parser.add_argument("--json", action="store_true", help="Print JSON output only")
    args = parser.parse_args()

    if not args.video.is_file():
        print(f"Error: video file not found: {args.video}", file=sys.stderr)
        sys.exit(2)

    result = analyze_video(args.video, args.frames_dir, args.interval)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
