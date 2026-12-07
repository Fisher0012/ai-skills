---
name: programmatic-video-qa
description: Trigger ALWAYS and IMMEDIATELY whenever the user types "/vqa", "/vqa spec", "/vqa report", or "/vqa lock", or asks to inspect, critique, benchmark against reference videos, fix, or optimize AI/programmatic promo, product-demo, or social explainer videos (Remotion, HTML/Canvas, Python/FFmpeg, TTS). Supports pre-production Reference-to-Spec storyboard gating ("/vqa spec") and closed-loop post-render audiovisual QA + auto-fix re-rendering ("/vqa", capped at 2 auto-loops) with a Patch-vs-Rebuild gate, Plain-Talk feedback translation, Scene Lock to protect good scenes, Ceiling Escalation, and Style DNA persistence.
---
# programmatic-video-qa

Bridge the craft gap between amateur "moving webpage PPT" renders and high-retention social promo videos by combining **pre-production Reference-to-Spec gating**, **multimodal frame + audio checkups**, **plain-talk feedback translation**, and **closed-loop code/audio re-rendering**.

Script and reference root: `/Users/donnie/Desktop/AI-Skills/programmatic-video-qa` (repo: `Fisher0012/ai-skills`).

## When to Use

- `/vqa` (Default Closed-Loop Audit & Fix): Inspect a rendered video (optionally alongside 1 to 2 reference videos and user plain-talk feedback), diagnose visual/motion/audio gaps, fix code/TTS/SFX/layout, re-render, and verify the new MP4 (max 2 auto-loops).
- `/vqa spec` (Pre-Production Reference-to-Spec Gate): Before writing video code, dissect 1 to 2 reference videos into a hard scene-by-scene production spec (focal scale rhythm, dark/light alternation, word-count caps, 3-layer audio/SFX map, native 9:16 layout, TTS phonetic dictionary).
- `/vqa report` (Read-Only Diagnostic & Work-Order): Output a plain-talk teardown + timestamped engineering fix work-order without modifying project files.
- `/vqa lock` (Style DNA Persistence): Extract verified parameters from an approved video into `video-style-dna.json` so future automated videos inherit the winning formula on frame 0.

## Why Video QA Needs More Than Generic Bug-Fixing (The 4-Layer Convergence Mechanism)

Unlike binary software bugs, a video can render with zero code errors and still feel terrible. Apply these 4 mechanisms on every `/vqa` run:

1. **Layer 1 - Patch vs. Rebuild Gate (修补 vs 重构分流门禁)**:
   - Before tweaking CSS numbers, test whether the video has a **Structural Skeleton Defect**: (a) a `16:9` landscape canvas shrunk inside a `9:16` vertical frame with giant static top/bottom banners, (b) `100%` locked outer chrome where focal content stays `< 40%` of the screen for the whole video, or (c) wall-of-text script unsuitable for spoken video.
   - If ANY skeleton defect exists, **refuse cosmetic patching**. Switch to **Skeleton Rebuild**: redesign the canvas/camera layout (e.g., native `1080x1920` vertical reflow, alternating full-bleed `80%` dark UI zooms) before re-rendering.
2. **Layer 2 - Plain-Talk Translator & Scene Lock (大白话翻译 + 好镜头防倒退锁)**:
   - Read `references/craft-and-translation-matrix.md` to translate colloquial user complaints ("太像PPT", "字看不清", "声音很干", "某几秒很挤") into exact typography, zoom, spring, silence-trim, BGM-ducking, and SFX parameters.
   - **Scene Lock**: On round 2+ iterations, LOCK every scene and audio layer the user already approved or did not flag. Re-render and splice/update ONLY the targeted scenes or audio tracks so fixing Scene 2 never degrades Scene 4.
3. **Layer 3 - 2-Loop Ceiling Breaker & Asset Escalation (2 轮熔断与物理上限换件)**:
   - Cap automatic `Audit -> Fix -> Re-render -> Verify` at **2 loops**.
   - If the output still falls short of reference quality after 2 loops (or on a user's follow-up complaint), DO NOT blindly tweak CSS a 3rd time. Separate **Code-Fixable Gaps** from **External Asset Ceilings** (e.g., robotic free TTS engine, missing crisp Foley SFX WAVs, missing real dark-mode product UI captures) and present 2 to 3 concrete A/B asset-upgrade choices for user sign-off.
4. **Layer 4 - Winning Style DNA Persistence (`video-style-dna.json`)**:
   - Once a video hits the user's quality bar (or on `/vqa lock`), save its proven tokens (type scale, focal occupancy, spring presets, BGM `-18dB` ducking, SFX map, and `tts_phonetic_lexicon`) to `video-style-dna.json` in the project root for zero-friction reuse.

## Workflow

### Mode A: Pre-Production Spec (`/vqa spec`)
1. Inspect the user's reference video(s) multimodally AND run `python3 /Users/donnie/Desktop/AI-Skills/programmatic-video-qa/scripts/inspect_video.py <ref.mp4> --frames-dir /tmp/vqa_ref_frames --interval 2.5`.
2. Follow Section 1 of `references/craft-and-translation-matrix.md` to extract the **Structural Bones** (never copy only header chrome/colors while ignoring camera zoom, dark/light full-screen flips, interactive cursor/counter motion, and BGM+SFX).
3. Produce a locked **Production Spec & Timed Storyboard** (scene timestamps, focal occupancy `%`, on-screen text `<= 22` CJK chars/card, causal action per scene, 3-layer audio plan, `display_subtitle` vs `tts_spoken_text` alias table, and native `16:9` / `9:16` layout rules) as a hard gate before coding.

### Mode B: Post-Render Audit & Closed-Loop Fix (`/vqa` & `/vqa report`)
1. **Deterministic Pre-Flight (`inspect_video.py`)**:
   - Run `python3 /Users/donnie/Desktop/AI-Skills/programmatic-video-qa/scripts/inspect_video.py <target.mp4> --frames-dir /tmp/vqa_target_frames --interval 2.5` (and on reference videos if provided).
   - Check resolution, aspect ratio, audio presence, mean/max dB, and dead-silence ratio (`> 20%` silence flags missing BGM or choppy TTS pauses).
2. **Multimodal 7-Dimension Audit**:
   - Watch/listen to the video AND inspect extracted frames in `/tmp/vqa_target_frames` against `references/craft-and-translation-matrix.md`:
     1. **3-Second Hook & Pattern Interrupts** (visual contrast & motion in `0-3s`, full-bleed dark/light flips every `8-12s`).
     2. **Aspect-Ratio Native Framing** (zero `16:9`-inside-`9:16` shrunk letterbox boxes; focal UI occupies `65%-85%`).
     3. **On-Screen Reading Budget & CJK Legibility** (`<= 10` char headline, `<= 22` char card body, zero microscopic side-rail clutter).
     4. **Causal Interactive Motion vs. Static Slides** (cursor clicks, paste/scan sweeps, rolling counters, staggered spring entrances - zero uniform slow fades).
     5. **Voiceover Cadence & Pronunciation** (natural brisk pace, `< 0.25s` inter-sentence dead air, zero mispronounced English/brand tokens like `SkillHub` or `GitHub`).
     6. **BGM & Synced UI Foley SFX** (ducked BGM bed + crisp `pop/click/whoosh/tick/stamp` hits synced to visual actions).
     7. **Conversion / CTA Clarity** (scannable search/action cue in final beat without cluttering the entire runtime).
3. **Classify Defects & Decide Patch vs. Rebuild**:
   - Group defects into **P0 结构/劝退硬伤** (skeleton mismatch, dry/broken audio, unreadable mobile text, mispronounced brand name) and **P1 质感与节奏提升** (missing SFX, flat easing, weak hook contrast).
   - If `/vqa report` was requested, stop here and output the **Plain-Talk Diagnosis + Timestamped Engineering Fix Work-Order**.
4. **Execute Fix, Re-Render & Verify (Closed-Loop `/vqa`, Max 2 Loops)**:
   - If inside the video's codebase/workspace: apply `Scene Lock` to already-good scenes, execute the Patch or Skeleton Rebuild across layout/motion/TTS/SFX/FFmpeg mix, and re-render the MP4.
   - If invoked in a separate chat without codebase access: output a copy-paste **Code-Level Rework Prompt** containing exact frame timestamps, pixel/scale numbers, TTS phonetic replacements, and FFmpeg audio-mix commands for the production Agent.
   - Re-run `inspect_video.py` AND visually/aurally inspect the newly rendered MP4 to verify every P0/P1 fix landed without regressions.
5. **Handoff & Next-Round Guidance**:
   - Deliver the updated video with a concise 4-part summary: **本轮走的是「局部精修」还是「骨架重排」** -> **已修好的具体秒数与变化** -> **客观声画指标对比（时长/响度/留白率/占屏比）** -> **一句话下一步引导**（满意可输入 `/vqa lock` 固化成项目母版；哪里还不顺眼直接用大白话指出秒数，下一轮锁死其他镜头单改那一处；若已达当前 TTS/素材上限则给出 A/B 换件建议）。

## Gotchas

- **Never ship a "vertical" video by letterbox-shrinking a 16:9 composition**: Always build dedicated `9:16` scene geometry or zoomed focal crops.
- **Never feed raw English product/GitHub slugs directly into Chinese TTS**: Always split `subtitleText` (exact spelling on screen) from `ttsText` (verified phonetic/spoken phrasing).
- **Never judge a rendered video from code alone**: Always run `inspect_video.py` and inspect actual rendered frames and audio metrics before claiming an optimization worked.
