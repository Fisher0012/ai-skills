---
name: programmatic-video-qa
description: Trigger ALWAYS and IMMEDIATELY whenever the user types "/vqa", "/vqa spec", "/vqa report", or "/vqa lock", or asks to inspect, critique, benchmark against reference videos, fix, or optimize AI/programmatic promo, product-demo, or social explainer videos (Remotion, HTML/Canvas, Python/FFmpeg, TTS). v1.1 enforces a Step-0 Fail-Closed BOM Gate (blocking Pillow slide-stitching fallbacks, fake code-drawn UI boxes, synthetic sine-beep SFX, and mechanical TTS before rendering), plus Reference-to-Spec storyboard gating ("/vqa spec"), Patch-vs-Rebuild gating, Plain-Talk translation, Scene Lock, and Style DNA persistence.
---
# programmatic-video-qa (v1.1)

Bridge the craft gap between amateur "moving webpage PPT" renders and high-retention social promo videos by enforcing a **Step-0 Fail-Closed Asset & Engine Gate**, **Reference-to-Spec storyboard gating**, **multimodal frame + audio checkups**, and **closed-loop re-rendering**.

Script and reference root: `/Users/donnie/Desktop/AI-Skills/programmatic-video-qa` (repo: `Fisher0012/ai-skills`).

## When to Use

- `/vqa` (Default Closed-Loop Audit & Fix): Run Step-0 BOM Gate + multimodal audit, fix or rebuild, re-render, and verify (or halt immediately if Engine/UI/Audio prerequisites fail).
- `/vqa spec` (Pre-Production Reference-to-Spec Gate): Dissect 1 to 2 reference videos into a hard scene-by-scene production spec + BOM checklist before writing video code.
- `/vqa report` (Read-Only Diagnostic & Work-Order): Output plain-talk diagnosis + BOM gap check + timestamped engineering work-order without modifying files.
- `/vqa lock` (Style DNA Persistence): Save verified parameters from an approved video into `video-style-dna.json`.

## Step 0: Fail-Closed BOM Gate (3 Mandatory Parts Check - Run BEFORE Any Fix or Render)

Why this is Step 0 (not a round-3 afterthought): Attempting high-craft camera zooms, cursor interactions, and sound design on top of a crippled sandbox engine, fake drawn boxes, or synthetic beeps produces worse garbage than a plain slide deck. Check all 3 parts FIRST:

1. **Engine Gate (渲染引擎能力门禁)**:
   - Verify whether the current environment can actually run a **real browser/DOM motion engine** (`Remotion` or `Playwright`/headless Chromium 30-60fps frame capture).
   - **HARD BAN**: Never fall back to Python `Pillow`/`PIL`/`matplotlib` static image drawing + FFmpeg `xfade` slide-stitching to imitate motion-graphics reference videos. If browser/Remotion rendering is blocked by sandbox permissions, **STOP rendering immediately**, write the clean Remotion/HTML project files to disk, and give the user a 1-command run instruction for local terminal or **Antigravity**.
2. **Real UI Asset Gate (真实界面素材门禁)**:
   - Check whether product demo scenes use **real high-res product screenshots, real screen recordings, or live renders of the actual product HTML/app**.
   - **HARD BAN**: Never hand-draw fake schematic "mock UI boxes" in CSS/Pillow to represent a real software interface. If real screenshots/recordings or the real HTML app path are missing, **STOP and ask the user for 2 to 4 real screenshots (or locate the real product HTML in the repo)** before rendering.
3. **Real Audio & Voice Gate (真实音源与真音效门禁)**:
   - Check TTS voice quality (plus English brand pronunciation) and verify that **real `.mp3` BGM and real `.wav`/`.mp3` Foley SFX files** (`click`, `pop`, `whoosh`, `stamp`) exist on disk.
   - **HARD BAN**: NEVER use FFmpeg `sine` / `aevalsrc` / synthesized electronic beeps or white-noise bursts to fake UI Foley SFX - synthesized beeps sound cheap and broken. Better zero SFX (and explicitly request/fetch a real WAV SFX pack) than fake synthesized beeps. If only a robotic system TTS is available, flag the TTS bottleneck upfront and ask the user to switch to a high-realism TTS API (Doubao / MiniMax / ElevenLabs / Gemini TTS) or provide voice audio.

## Post-Gate Convergence Rules (Once Step 0 Passes)

1. **Patch vs. Rebuild Gate (修补 vs 骨架重构)**:
   - If the target video has a **Structural Skeleton Defect** - (a) `16:9` shrunk inside a `9:16` vertical frame with giant static top/bottom banners, (b) `100%` locked outer chrome where focal content stays `< 40%` of the screen, or (c) wall-of-text script - **refuse cosmetic CSS patching** and rebuild the native canvas/camera choreography first.
2. **Plain-Talk Translator & Scene Lock (大白话翻译 + 好镜头防倒退锁)**:
   - Use `/Users/donnie/Desktop/AI-Skills/programmatic-video-qa/references/craft-and-translation-matrix.md` to translate colloquial feedback into exact scale, typography, spring, and audio parameters.
   - **Scene Lock**: On round 2+, lock all unflagged scenes and audio tracks; re-render only the targeted scene/track.
3. **2-Loop Circuit Breaker & Style DNA Lock**:
   - Cap auto-fix re-renders at 2 loops. Once approved (or on `/vqa lock`), persist winning tokens and the `tts_phonetic_lexicon` into `video-style-dna.json`.

## Workflow

### Mode A: Pre-Production Spec (`/vqa spec`)
1. Inspect reference video(s) multimodally and run `python3 /Users/donnie/Desktop/AI-Skills/programmatic-video-qa/scripts/inspect_video.py <ref.mp4> --frames-dir /tmp/vqa_ref_frames --interval 2.5`.
2. Run the **Step 0 BOM Gate** on the current workspace (confirming Remotion/Playwright readiness, real UI screenshots/HTML path, real BGM/SFX audio files, and neural TTS). List any missing parts upfront before writing scene code.
3. Output the **Timed Storyboard & Structural Spec** per `references/craft-and-translation-matrix.md` (focal occupancy `65%-85%`, dark/light full-screen alternation every `8-12s`, `<= 22` CJK chars/card, causal cursor/counter actions, `display_subtitle` vs `tts_spoken_text` map, and native `9:16` vs `16:9` layout).

### Mode B: Post-Render Audit & Closed-Loop Fix (`/vqa` & `/vqa report`)
1. **Run `inspect_video.py` + Step 0 BOM Audit FIRST**:
   - Run `python3 /Users/donnie/Desktop/AI-Skills/programmatic-video-qa/scripts/inspect_video.py <target.mp4> --frames-dir /tmp/vqa_target_frames --interval 2.5`.
   - Audit the production codebase against **Step 0 (Engine / Real UI / Real Audio & SFX)**.
   - **Fail-Closed Rule**: If the codebase failed Step 0 (e.g., used Pillow static slide stitching, fake drawn boxes, or FFmpeg `sine` beep SFX), **HALT blind re-rendering**, report the exact Step-0 violations plainly, and either switch to the real stack (if available) or pause for the missing assets / Antigravity handoff.
2. **Multimodal 7-Dimension Audit**:
   - Inspect video + audio + extracted frames across: (1) `0-3s` Hook & Pattern Interrupts, (2) Native Aspect Framing (zero `16:9`-in-`9:16` letterbox), (3) Reading Budget (`<= 10` char headline, `<= 22` char card), (4) Causal Interactive Motion (cursor, paste/scan, counters, spring easing), (5) Voice Cadence & Brand Pronunciation, (6) Ducked BGM (`-18dB`) + Real WAV Foley SFX, (7) Clean CTA.
3. **Execute Fix or Deliver Work-Order**:
   - On `/vqa report` (or without codebase access): output Plain-Talk Diagnosis + Step-0 BOM Replacement List + Timestamped Rework Prompt.
   - On `/vqa` (when Step 0 passes): apply `Scene Lock`, execute Patch or Skeleton Rebuild, re-render, and re-verify via `inspect_video.py` + multimodal frame/audio check before delivering.

## Gotchas

- **Never fake motion graphics with Pillow/static PNG slides or fake SFX with FFmpeg sine waves**: Fail closed at Step 0 instead of shipping garbage.
- **Never letterbox-shrink a 16:9 canvas into the middle of a 9:16 vertical video**: Build native `1080x1920` vertical scenes or zoomed focal crops.
- **Never feed raw English brand slugs (`SkillHub`, `GitHub`) directly into Chinese TTS**: Split `subtitleText` from verified `ttsText`.
