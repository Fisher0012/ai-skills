# Xiaohongshu Graphic Note QA Rubric & Safe Rewrite Reference

Compact operational rubric loaded by `xhs-note-qa` during `/xhs`, `/xhs report`, and `/xhs review`.

## 1. Visual Safe Zones & 3:4 Canvas Standards

- **Recommended Canvas**: `1080 x 1440` (`3:4` portrait). Keep every slide in a carousel on the exact same aspect ratio to prevent jarring crop jumps.
- **Feed Thumbnail Readability (Cover Only)**: In Xiaohongshu's 2-column discovery feed, the cover renders at ~180px wide.
  - Main cover headline: ideally `6-14` bold CJK characters, minimum `>= 64px` on a `1080px` canvas.
  - Single visual focal point + `25%-35%` breathing room; never cram 4+ dense paragraphs onto the cover.
- **UI Overlay Safe Zones (on `1080 x 1440`)**:
  - Top `>= 90px` (top-right `1/N` page badge occupies ~`140x70px`).
  - Bottom `>= 110px` (pagination dots + bottom bar overlay).
  - Left/Right `>= 64px` outer margin.
- **CJK Typography Floor**:
  - Body text `>= 28px` (hard floor `24px`) on `1080px` width; `line-height` `1.65-1.82`.
  - Zero line-start punctuation (`，。！？、：；）》】`) on wrapped lines.
  - Zero mid-word English/code splits (`tokens.css` must not wrap as `token` + `s.css`).

## 2. High-Risk Word Categories & Natural Safe Rewrites

Never neuter copy into boring bureaucratic prose; replace risky words with concrete, specific, verifiable expressions:

| Risk Category | High-Risk Examples | Safe, Punchy Rewrites |
| :--- | :--- | :--- |
| 绝对化用语 | 最强 / 全网最低 / 100% 有效 / 史上第一 | 实测目前最顺手 / 同档少见 / 亲测踩坑总结 / 我用下来最稳的一套 |
| 站外引流词 | 加微信 / VX / 绿泡泡 / 关注公众号领 | 评论区扣关键词 / 置顶笔记自取 / 主页合集里看完整清单 |
| 医疗/财经承诺 | 根治 / 稳赚不赔 / 必涨 / 保本翻倍 | 个人记录非投资建议 / 历史数据复盘 / 实测缓解体验（不替代诊疗） |
| 诱导互动词 | 不转不是 / 求点赞求收藏 / 一键三连 | 怕后面找不到可以先存一下 / 你平时卡在哪一步，评论区聊聊 |

## 3. Anti-AI-Slop Replacement Matrix

| AI-Slop Signal | Why It Hurts on XHS | Human Replacement Pattern |
| :--- | :--- | :--- |
| 不仅如此 / 总而言之 / 综上所述 / 值得注意的是 | Reads like a translated essay; kills swipe momentum | Drop the connector completely; lead with the concrete point or number |
| 赋能 / 抓手 / 底层逻辑 / 颗粒度 / 一站式 / 颠覆性 | Corporate buzzwords trigger instant scroll-past | Name the exact action, tool, cost, or outcome in plain spoken Chinese |
| 3-level nested bullet lists with bold colons on every line | Looks like raw ChatGPT output | 1-2 sentence conversational blocks with natural line breaks |
| Generic ending ("希望这篇文章对你有帮助！") | Zero engagement hook | Specific low-friction question or save trigger tied to the note's topic |

## 4. Post-Publish Funnel Diagnosis (`/xhs review`)

| Metric Pattern | Primary Bottleneck | Targeted Next-Note Experiment |
| :--- | :--- | :--- |
| Impressions `< 200` within 24h | Compliance flag, duplicate/low-originality asset, or account cold-start/weight dip | Re-check banned words & visual originality; avoid recycled templates without new data; post cleanly on regular cadence |
| Impressions normal, CTR `< 5%` | Cover thumbnail illegible or title lacks clear payoff / search intent | Enlarge cover hook, tighten title to concrete number + outcome, test higher-contrast cover layout |
| CTR healthy (`>= 8%`), low saves (`< 3%` of views) | Inner slides too dense, generic, or failed to deliver the cover's promise | Cut text per slide by 30%, add a concrete checklist/comparison table on slide 3-4 |
| Good saves, near-zero comments | Ending card / body CTA gives no easy conversation hook | End with a sharp A/B opinion question or a specific "which step stuck you?" prompt |

## 5. Project-Level Memory Template (`xhs-qa-rules.md`)

When a project does not yet have `xhs-qa-rules.md`, create it after the first `/xhs` or `/xhs review` run using this compact structure:

```markdown
# xhs-qa-rules.md

## 账号人设与语气边界
- 账号定位：
- 目标读者：
- 禁区与雷区：

## 视觉与版式锁定规则
- 固定画幅与模板：
- 常见排版踩坑（已修防复发）：

## 高频错题本 & 复盘验证规律
- [YYYY-MM-DD] 问题/规律 -> 固化规则
```
