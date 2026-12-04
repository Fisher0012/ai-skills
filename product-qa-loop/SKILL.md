---
name: product-qa-loop
description: Trigger ALWAYS and IMMEDIATELY whenever the user types "/test" or "/test report", or asks to thoroughly test, QA, bug-hunt, or regression-test a product iteration across Web, WeChat Mini Program, Mobile App, or API/CLI. Defaults to Closed-Loop Mode ("/test"): builds an 8-dimension baseline + platform-adapted test matrix, hunts beyond the happy path, auto-fixes confirmed P0/P1 bugs, runs mandatory re-verification and smoke regression (capped at 2 loops to prevent infinite spinning), updates project regression memory, and hands off a clean build plus a short human/real-device spot-check list. Use "/test report" for read-only bug reporting without code edits.
---
# product-qa-loop

Eliminate basic, easily caught bugs before a product iteration reaches the user by enforcing an evidence-backed, closed-loop test-fix-verify protocol across Web, WeChat Mini Programs, Mobile Apps, and APIs/CLIs.

## When to Use

- The user types `/test` (Default Closed-Loop Mode: Test -> Fix P0/P1 -> Re-Verify & Smoke Regression, max 2 loops).
- The user types `/test report` (Read-Only Mode: Test and output bug report only, no code edits).
- The user finishes a feature or product iteration and asks to thoroughly test, QA, find edge-case bugs, or verify stability before human review.

## Core Principles (Non-Negotiable Guardrails)

1. **Anti-Happy-Path Rule**: Passing only the ideal main flow is NEVER a pass. Every test run MUST probe empty states, boundary/bad inputs, double-clicks, back-navigation, layout overflow, permission/auth failures, and console/network errors.
2. **No-Evidence-No-Pass Rule**: Never claim a test passed by guessing from code. Tag EVERY check with one of three honest verification levels:
   - `[实测通过]`: Executed against the live running app (browser, Playwright, `miniprogram-automator`, simulator, API call, or visual screenshot inspection).
   - `[静态检查]`: Verified only by reading source code, templates, or configs (explicitly NOT runtime proof).
   - `[待人工真机复核]`: Blocked by real hardware or closed ecosystem (e.g., WeChat Pay, real-device camera/notch/gesture); must be placed into the final Human Spot-Check list.
3. **Reconnaissance-First**: Inspect the actual rendered UI, routes, screenshots, and console/network logs before asserting behavior.
4. **Strict Fix-and-Verify Discipline**: Fixing Bug A frequently breaks Flow B. After any code fix, ALWAYS re-verify the exact failed case with fresh evidence AND run a smoke regression on affected core flows.
5. **Circuit Breaker (Max 2 Auto-Fix Loops)**: Never spin endlessly. Cap automatic Test -> Fix -> Re-Verify at 2 loops. If a P0/P1 still fails after 2 loops, stop immediately and escalate the root cause to the user.

## The 8 Universal Baseline Quality Dimensions

Adapt each dimension to the current product rather than treating it as a rigid form:

1. **Core E2E Flows (核心主流程)**: Full entry-to-completion user journeys and state persistence after reload or re-entry.
2. **Empty, Loading & Error States (空态/加载态/报错态)**: First-time zero data, slow request spinner, API 500/timeout - no blank white screens, no stuck spinners, clear fallback UI.
3. **Boundary & Negative Inputs (边界与异常输入)**: Empty submit, whitespace-only, very long strings, emoji/special chars, zero/negative/huge numbers, invalid formats, rapid double-click / duplicate submit.
4. **Navigation, Back & State Continuity (导航返回与状态恢复)**: Back button, direct deep-link or share-card entry, tab switching, mid-form exit and re-entry, list refresh after create/edit/delete.
5. **Layout, Viewport & Visual Polish (视觉布局与多端适配)**: Small mobile viewport (`375px`) vs desktop, no horizontal overflow, no overlapping/clipped text or buttons, safe-area bottom inset, keyboard not blocking active inputs, no broken images.
6. **Auth, Permissions & Dirty Cache (权限/登录态/脏缓存)**: Logged-out access, expired token/session, user rejects permission prompt (location, camera, album, notification), corrupted or stale local storage.
7. **Console, Network & Silent Failures (控制台与静默失败)**: Zero uncaught runtime/JS errors, zero unhandled Promise rejections, no 4xx/5xx API errors swallowed silently without user feedback.
8. **QA Regression Memory (历史防复发回归)**: Check for a project regression list (`qa-regression.md`, `context/QA_REGRESSION.md`, or bugs previously reported by the user in this conversation) and re-test all historical bugs FIRST.

## Platform Adapters

Detect the product platform first and apply its native verification strategy and pitfalls:

### Web / H5
- **Execution**: Drive the live app via browser/Playwright on both desktop and mobile (`375x812`) viewports. Capture screenshots, console errors, and failed network responses.
- **Extra Pitfalls**: Browser back/forward cache, page refresh losing query params or state, CORS/mixed content, focus/scroll lock after modal close.

### WeChat Mini Program (微信小程序)
- **Execution**: If WeChat DevTools CLI/HTTP is available, run `miniprogram-automator` against the simulator and capture screenshots. If DevTools automation is unavailable in the current environment, perform deep static WXML/WXSS/JS/JSON + logic/API testing, tag items honestly as `[静态检查]`, and isolate real-device checks cleanly.
- **Extra Pitfalls**:
  - `onLoad` vs `onShow` data staleness when returning via `wx.navigateBack`.
  - `setData` oversized payload (approaching 1MB limit) or missing path updates.
  - `wx.navigateTo` exceeding the 10-page stack limit, or using `navigateTo` on a `tabBar` page instead of `wx.switchTab`.
  - Custom navigation bar overlapping the top-right WeChat capsule button, or bottom CTA colliding with iOS `env(safe-area-inset-bottom)`.
  - `wx.showLoading` without `wx.hideLoading` in `finally` / `complete` (permanently freezing UI on error).
  - User rejecting `wx.login`, phone number, privacy modal, or album/camera authorization.
  - Share card (`onShareAppMessage`) landing directly on an inner page with missing params or no home-return path.
  - Rapid double-tap on submit/pay buttons triggering duplicate requests.

### Mobile App (iOS / Android / Flutter / RN)
- **Execution**: Use simulator/Maestro/Appium or unit/integration runners when available; otherwise static + API verification plus real-device handoff.
- **Extra Pitfalls**: Cold start vs background-to-foreground resume, OS permission denial and re-prompt, soft keyboard covering inputs, notch/home-indicator safe areas, offline-to-online reconnect.

### API / CLI / Automation Script
- **Execution**: Run live calls with valid, empty, malformed, boundary, and duplicate/concurrent payloads.
- **Extra Pitfalls**: Non-zero exit codes, missing idempotency, leaked secrets in logs, unclear error messages, unhandled timeouts.

## Closed-Loop Workflow (`/test`)

### Step 0: Detect Context & Load Regression Memory
1. Identify the product platform(s), entry points, and what changed in the current iteration.
2. Search for existing regression files (`qa-regression.md` or `context/QA_REGRESSION.md`) or prior user-reported bugs in the conversation.

### Step 1: Build Compact Test Matrix
Draft a prioritized test matrix covering:
- All historical regression cases (if any).
- Applicable checks across the 8 Baseline Quality Dimensions + Platform-Specific Pitfalls.
- 2 to 3 Exploratory "Hostile User" scenarios tailored to this specific product's business logic.

### Step 2: Execute Full Pass (Round 1)
Run the matrix and classify every real defect by severity:
- **P0 (阻断必修)**: Crash, blank screen, core flow broken, data loss, silent failed submit, severe console/API error.
- **P1 (高优必修)**: Basic edge-case failure (double-click duplicate, missing empty/error state, back-nav stale data, layout overlap/clipping, unhandled permission denial).
- **P2 (低优建议)**: Minor visual polish or optional UX tweak. Record it, do NOT risk breaking working code for P2 unless trivial.

If the user invoked `/test report`, stop here and jump directly to Step 4.

### Step 3: Auto-Fix P0/P1 & Mandatory Re-Verify Loop (Max 2 Loops)
1. If P0 + P1 count is 0, proceed immediately to Step 4.
2. Fix all confirmed P0 and P1 defects using the smallest sound code change (no unrelated refactoring).
3. **Mandatory Re-Verify**: Re-run every previously failed case to confirm it passes with fresh evidence, AND run a **Smoke Regression** on affected core flows to confirm nothing else broke.
4. Repeat at most once more (total cap: 2 fix-verify loops). If any P0/P1 remains unresolved after Loop 2, stop fixing and escalate it clearly as a Blocker with root-cause diagnosis.

### Step 4: Update Regression Memory & Deliver Handoff
1. When working inside a local project folder and P0/P1 or user-reported bugs were found, append concise one-line regression entries to `qa-regression.md` (or `context/QA_REGRESSION.md` if `context/` exists) so future `/test` runs automatically re-check them.
2. Output a concise, scannable **QA 闭环交付报告** in the user's language with these 5 sections:
   - **验收结论**: `可体验 (Ready for UAT)` or `存在阻塞项 (Blocked)` + actual loop count (`1/2` or `2/2`).
   - **已自动修复并复测通过**: Table or bullet list of fixed P0/P1 bugs (`问题 | 根因与修复 | 复测状态与证据标签`).
   - **未修项 / 阻塞项 / P2 建议**: Any escalated blockers or deferred P2 items (omit if none).
   - **8 维基础质量覆盖摘要**: Compact status across the 8 dimensions showing `[实测通过]` / `[静态检查]` / `[待人工真机复核]`.
   - **给你的 3 分钟人工/真机抽检清单**: Maximum 5 concrete, high-value spot-checks that genuinely require human eyes or real phone hardware.

## Gotchas

- **Never fake runtime execution**: If a WeChat Mini Program simulator or browser cannot run in the current sandbox, NEVER write `[实测通过]`. Be transparent with `[静态检查]` and put the live check into the 3-minute spot-check list.
- **Never skip Smoke Regression after a fix**: Even a 1-line fix can break state flow or layout on another screen. Always verify both the fix and its blast radius.
- **Do not over-refactor during QA**: `/test` fixes confirmed defects with surgical precision; it is not an excuse to rewrite architecture.
