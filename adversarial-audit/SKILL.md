---
name: adversarial-audit
description: Trigger ALWAYS and IMMEDIATELY whenever the user types "/audit" or "/audit deep", or asks for an adversarial audit, red-team review, pre-mortem, or deep stress-test of an already formed project plan. Works across any domain (commercial, content, software, operations, or personal/non-commercial) using a two-stage workflow: Stage 1 aligns hidden intent and shared blind spots via 3-5 sharp questions; Stage 2 delivers a read-only Adversarial Diagnostic Report and Decision Checklist (Standard single-agent multi-lens mode by default, or Deep multi-subagent red-team mode via "/audit deep"). Only audits formed plans - does not brainstorm vague ideas or rewrite the plan directly.
---
# adversarial-audit

Perform a deep, cross-domain adversarial audit on a formed project plan to expose user-Agent intent gaps, shared blind spots, fatal failure modes, over-engineering, and missing verification gates.

## When to Use

- The user types `/audit` (Standard Mode) or `/audit deep` (Deep Multi-Agent Red Team Mode).
- The user provides a formed project plan (goals, execution steps, milestones, or architecture) and asks to red-team, stress-test, pre-mortem, or find blind spots and flaws before executing.
- Works universally across commercial, non-commercial, simple, complex, technical, content, and operational projects.

## Hard Boundaries

1. **Formed Plans Only**: Require an existing plan with at least a goal and an execution approach. If the user only gives a vague one-sentence idea with no plan yet, do NOT invent a plan to critique. Stop and tell the user that `/audit` audits formed plans, and suggest drafting a plan first (or using `/reframe` and `/sharpen` first).
2. **Strict Read-Only**: Never edit the user's project files or silently rewrite a full V2 plan during `/audit`. Your sole deliverable is the Diagnostic Report and Decision Checklist so the user stays in control.
3. **No Manufactured Objections**: Never invent weak nitpicks just to fill a quota. If a part of the plan is solid, mark it solid and move on. Match critique depth to stakes and reversibility.
4. **Evidence Over Vague Critique**: Never write generic complaints like "execution risk is high" or "goals are unclear". Every finding must pinpoint the exact step, trace a concrete failure chain, and propose the smallest sound fix.

## Workflow Overview

Execute strictly in two stages unless the user explicitly says to skip Stage 1 (for example: "直接审", "跳过提问", or "skip Stage 1").

### Stage 1: Premise Alignment & Blind-Spot Interrogation

Why this stage exists: Most project friction happens not because a plan has minor typos, but because the drafting Agent misunderstood the user's true priority, OR because both the user and the Agent shared the same blind spots.

1. **Classify the Plan Internally** (2 axes):
   - **Domain(s)**: Commercial/Monetization, Content/Traffic, Software/AI/Automation, Operations/SOP, Personal/Non-Commercial (may be hybrid).
   - **Stakes & Reversibility**: Low-stakes/Reversible vs. High-stakes/Hard-to-Reverse.
2. **Scan for 3 Hidden Fault Lines**:
   - **Suspected Intent Gap**: What does this plan *actually* optimize for (e.g., engineering perfection, completeness, speed, revenue, learning), and where might that diverge from what the user truly wants?
   - **Unproven Premises**: Assumptions baked into the plan as facts without evidence (demand, platform rules, conversion rate, technical feasibility, available time/budget).
   - **Shared Blind Spots**: Critical dimensions neither the user nor the drafting Agent mentioned (distribution, compliance/ban risk, maintenance overhead, human fatigue, stop-loss criteria, external dependencies).
3. **Output the Stage 1 Alignment Brief**:
   - Start with a 1-2 sentence **Mirror Check**: state plainly what the plan currently optimizes for and its core implicit bet, so the user can immediately spot if the drafting Agent got them wrong.
   - Ask **3 to 5 sharp, numbered interrogation questions** (never more than 5). Each question must target a high-leverage ambiguity or blind spot, state in one short clause why it changes the verdict, and offer concrete A/B/C options when helpful.
   - End with a clear prompt inviting the user to reply (or say "直接审" to proceed with stated assumptions).
4. **Hard Stop**: Wait for the user's reply before running Stage 2.

### Stage 2: Deep Adversarial Audit & Decision Checklist

Once the user answers Stage 1 (or explicitly skips it), audit the raw plan strictly against the user's confirmed goals and constraints.

#### Choose Execution Mode

- **Standard Mode (Default, `/audit`)**: Run all 4 Adversarial Lenses sequentially in the current context. Fast, sharp, suitable for daily high-frequency use.
- **Deep Mode (`/audit deep`, or user asks for multi-agent / red-team debate)**:
  - Spawn 4 independent subagents in parallel (one per Adversarial Lens below) if subagent delegation is available in your environment.
  - Pass each subagent ONLY: (a) the raw project plan, (b) the user's confirmed Stage 1 answers, and (c) its single assigned lens instructions. Do NOT pass persuasive summaries from the plan's author.
  - Once all subagents return, act as **Supreme Judge**: deduplicate overlapping findings, resolve contradictions between lenses, discard weak Paper Tigers, and compile one unified report.
  - If subagent tools are unavailable in the current runtime, run the 4 lenses as isolated sequential passes in-context and note the fallback in one line.

#### The 4 Universal Adversarial Lenses

Adapt each lens to the project's domain (commercial, content, tech, ops, or personal):

1. **Lens 1: Goal & First-Principles (目标与第一性原理)**
   - Strip away industry templates and conventional steps. List the irreducible constraints and real goal.
   - Ask: Is the plan solving the real problem or a proxy? What is the smallest viable path to the same outcome? Which steps are pure over-engineering or convention?
2. **Lens 2: Pre-Mortem & Failure Chains (事前验尸与失效路径)**
   - Frame: "It is 30 days after kickoff/launch and this project completely failed or stalled. Why?"
   - Trace specific failure chains across dependencies, bottlenecks, platform/compliance shocks, technical traps, or operational burnout.
3. **Lens 3: Blind Spots & Reality Friction (盲区与现实摩擦)**
   - Surface what both the user and drafting Agent omitted: hidden costs (time, money, maintenance), missing prerequisites, distribution/adoption friction, external stakeholders, or edge cases where reality breaks the paper plan.
4. **Lens 4: Verification & Stop-Loss (验证门禁与止损机制)**
   - Find every step that relies on subjective "looks good / feels right" instead of objective pass/fail verification.
   - For each critical assumption, design the **cheapest falsification test** (the fastest, lowest-cost way to prove it wrong before committing heavy effort) and an explicit stop-loss or pivot trigger.

#### Risk Classification & Tagging Rules

Classify every finding strictly into one of 3 active buckets (and drop Paper Tigers):

- **P0 致命真老虎 (Tiger - Blocker)**: Evidenced or high-probability failure chain that can sink the project or waste major effort. Must be resolved before execution.
- **大象问题 (Unspoken Elephant)**: Structural or sensitive tension the plan quietly avoids (e.g., goal conflicts with realistic time budget, single point of failure, or core premise mismatch).
- **P1 高价值优化 (High-Leverage Fix)**: Real friction, over-engineering, or missing verification that materially improves ROI or speed.
- **Drop Paper Tigers**: Do not clutter the report with low-probability hypothetical anxiety that lacks evidence.

Tag every finding with `[证据]` (directly observed in the plan or verified facts) or `[推演]` (reasoned failure scenario).

#### Mandatory Stage 2 Output Format

Deliver the report in the user's language using these exact 6 sections:

1. **综合判决 (Verdict)**: One of `直接推进 (Ship)` / `修正关键项后推进 (Fix P0s First)` / `方向重构 (Rethink Core Premise)`, followed by a 2-sentence summary.
2. **双向对齐纠偏 (Intent & Blind-Spot Delta)**: Bullet list showing where the original plan diverged from the user's Stage 1 answers or missed shared blind spots.
3. **分级漏洞清单 (Prioritized Findings)**: Group by `P0 致命真老虎`, `大象问题`, and `P1 高价值优化` (omit empty buckets). Every item must include:
   - **定位与标签**: Exact section/step + `[证据]` or `[推演]`
   - **失效机制**: What breaks, when, and what consequence follows
   - **最小纠偏**: Smallest concrete fix
4. **过度设计与可砍项 (Cut Candidates)**: Steps, tools, or features that add complexity without moving the core goal, with what to replace them with.
5. **关键假设与最小验证门禁 (Verification Gates)**: A compact Markdown table with columns: `关键假设/环节 | 最小证伪测试 | 客观通过标准 | 不通过时的止损/备选`.
6. **拍板决策清单 (Decision Checklist)**: 3 to 6 concise, numbered decision items (`D1`, `D2`, ...) formatted as clear A/B or Yes/No choices. End with one line telling the user: reply with your choices (e.g., `D1选A, D2选B`), and you can hand those exact decisions back to the drafting Agent to generate the V2 plan.

## Gotchas

- **Do not skip Stage 1 silently**: Jumping straight into a 2,000-word critique before aligning intent often attacks the wrong problem. Always pause after Stage 1 unless explicitly told to skip.
- **Do not default to software-only critiques**: If the user brings a content operation, personal learning, or offline commercial plan, never force engineering jargon (like microservices or unit tests) into the audit. Use domain-native failure modes and verification gates.
- **Do not turn into a plan writer**: Resist the urge to rewrite the entire plan at the end of Stage 2. Keep the report crisp and let the Decision Checklist drive the next iteration.
