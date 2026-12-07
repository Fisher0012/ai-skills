# Programmatic Video Craft & Plain-Talk Translation Matrix

## 1. Reference-to-Spec Dissection Checklist (`/vqa spec`)

When dissecting 1 to 2 reference videos BEFORE coding a programmatic promo/explainer video, extract **structural bones**, not just surface CSS colors:

| Dimension | What Amateur Agents Copy (Surface Skin) | What `/vqa spec` Extracts (Structural Bones) |
| :--- | :--- | :--- |
| **Camera & Scale Rhythm** | Static header bar + centered 35% box for 50s | Exact hero occupancy per scene (`75%-85%` full-bleed dark UI scenes alternating with `55%-65%` light concept scenes every `4-6s`) |
| **Visual Pattern Interrupts** | Uniform `opacity + translateY` card fade-ins | Specific visual breaks: dark/light full-screen flips, 2x zoom onto a single button/stat, 3D tilt + cursor highlight, meme/reaction cut, stamp slam |
| **Interactive Micro-Motion** | Pre-rendered static result screenshot | Live causal sequence: cursor enters -> clicks/pastes -> scan/progress -> result highlights / counter ticks up (`11.1K -> 28.1K`) |
| **Typography Density** | 60-120 tiny `14px-18px` words per slide | Hard cap: `<= 10` CJK chars for main headline, `<= 22` CJK chars per card, minimum readable size (`>= 42px` headline, `>= 26px` body on 1080p short edge) |
| **Audio Architecture** | Single dry robotic TTS track (`0` BGM, `0` SFX) | 3-layer mix: expressive brisk voiceover (`1.12x-1.22x` feel, `<0.25s` inter-sentence gap) + ducked rhythmic BGM (`-16dB` to `-20dB` under voice) + synced UI Foley SFX (`pop`, `click`, `whoosh`, `tick`, `stamp`) |
| **Aspect Ratio Strategy** | Shrinking 16:9 canvas into middle 30% of 9:16 | Native 9:16 single-column vertical reflow: hero UI zoomed/cropped to `65%-75%` width/height, zero permanent giant top/bottom banners |

---

## 2. The 7 Non-Negotiable Anti-"Moving PPT" Rules

1. **Zero 16:9-in-9:16 Letterbox Nesting (严禁竖屏套娃横屏)**:
   - On `9:16` (`1080x1920`), NEVER scale down a `16:9` frame into a tiny center strip padded by static top/bottom billboards.
   - Reflow natively for vertical viewing: stack headline (`top 12%-18%`) -> zoomed focal UI/diagram (`center 55%-65%`) -> clean subtitle zone (`bottom 15%-22%`, respecting platform safe areas).
2. **Hero Occupancy & Dark/Light Alternation (主视觉高占比与深浅呼吸)**:
   - Primary focal UI or visual centerpiece must occupy `65%-85%` of the active viewport during demo beats.
   - Alternate light conceptual frames with high-contrast dark UI/showcase frames at least once every `8-12s` so the viewer's eye never glazes over.
3. **Show Process, Not Static Cards (演进动作替代死卡片)**:
   - Every product capability scene needs at least one **causal action**: simulated typing/pasting, animated cursor click with ripple, live red/yellow highlight sweep, rolling number counter, checkmarks ticking sequentially, or stamp impact.
4. **Strict On-Screen Reading Budget (3 秒扫读字数硬顶)**:
   - Viewers cannot read a manual while listening to narration. Cap any single beat to **1 focal point** and **<= 25 visible CJK characters of primary copy** (strip decorative side-rail micro-labels that nobody can read on a phone).
5. **3-Layer Sound Design & Pronunciation Hygiene (三层声场与专有名词防读劈)**:
   - Never ship dry voiceover alone unless explicitly requested. Layer: (a) Voiceover at `-14 LUFS` target, (b) BGM bed ducked `-16dB` to `-20dB` below voice with smooth fade-in/out, (c) crisp subtle SFX (`-18dB` to `-22dB`) synced to key visual entrances/clicks/stamps.
   - Maintain a **TTS Phonetic Alias Map** in the script pipeline so mixed CJK + English tech terms never mispronounce (for example, test and alias `SkillHub`, `GitHub`, `Coze`, `m3u8`, `NAS`, `API` before full render, keeping display subtitles accurate while feeding TTS the clean phonetic text).
6. **Spring/Bezier Motion & Staggered Choreography (禁匀速线性动画)**:
   - Never use linear interpolation or uniform slow fades. Use snappy spring / `cubic-bezier(0.16, 1, 0.3, 1)` entrances (`10-16` frames), `3-5` frame stagger between list items, and brisk cuts on narration beats (`< 0.25s` dead air).
7. **Clean Broadcast Captions (高可读性无压迫字幕)**:
   - Avoid cramped dark pill boxes with tiny text or double-stacked banners. Use bold high-contrast CJK captions (`>= 44px` on `1080x1920`, `>= 38px` on `1920x1080`) with crisp stroke/drop-shadow or clean minimal backing, highlighting 1-2 power words per line when helpful.

---

## 3. Plain-Talk Feedback -> Engineering Parameter Translation Matrix

Users rarely speak in motion-design jargon. Translate colloquial complaints directly into deterministic code edits:

| User's Plain-Talk Complaint | Root Diagnosis | Deterministic Code / Pipeline Fix |
| :--- | :--- | :--- |
| 「像 PPT / 很呆板 / 没质感」 | Static outer chrome, `<40%` focal box, uniform opacity fades, zero camera zoom | Remove permanent outer frame on demo scenes; alternate full-bleed dark UI scenes (`80%` viewport); replace fades with spring zoom + cursor interaction + number counters |
| 「字太小 / 手机上看不清 / 太碎太挤」 | Too many cards/words per screen, desktop layout shrunk onto mobile | Cut secondary side-rails and sub-paragraphs; split dense scene into 2 beats or zoom `1.8x-2.4x` onto the active region; enforce `>= 28px` body / `>= 46px` headline |
| 「声音很干 / 像机器人念稿 / 没劲」 | Zero BGM, zero SFX, slow TTS rate, >0.4s inter-sentence gaps, flat intonation | Trim silence gaps `>0.22s` via ffmpeg/script; speed TTS to `1.12x-1.18x` or switch to expressive voice model; mix rhythmic BGM (`-18dB`) + UI `click/pop/stamp` SFX on frame timestamps |
| 「英文词念错了 / 断句很怪」 | Raw camelCase/brand tokens fed directly to CJK TTS; punctuation splits | Separate `display_subtitle` from `tts_spoken_text`; rewrite numbers/acronyms/brands into verified spoken aliases and natural comma cadence |
| 「竖屏版很难看 / 上下两坨黑的」 | Lazy 16:9-inside-9:16 letterbox wrapper | Trigger **Rebuild Gate**: build dedicated `1080x1920` vertical scene layout with single-column stacked cards and cropped/zoomed focal UI |
| 「开头留不住人 / 前几秒想划走」 | Slow title fade-in, generic intro copy, zero visual contrast in `0-3s` | Start at `t=0.0s` with immediate pain-point figure/glitch/zoom or sharp visual contrast + punchy hook SFX; cut throat-clearing intro words |
| 「改完这一版还是差点意思」 | Patching CSS on top of a broken storyboard or hitting TTS/asset ceiling | Trigger **Escalation Protocol**: lock approved scenes (`Scene Lock`), isolate whether bottleneck is Storyboard Skeleton vs. TTS Voice vs. Missing Real UI/SFX Assets, and offer concrete A/B swap |
