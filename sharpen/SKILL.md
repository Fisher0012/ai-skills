---
name: sharpen
description: Make an already clear task deeper (not bigger) by adding expert-level steps, raw source materials, methods, and objective acceptance criteria, then rewrite the prompt without executing it. Trigger ONLY when the user explicitly mentions "sharpen", "/sharpen", or asks to deepen and rewrite a prompt before running the task.
---
# sharpen

在不扩大任务范围的前提下，把已经明确的任务挖得更深，补齐顶尖专家会额外做的步骤、一手原始材料、具体方法工具和外部客观验收标准，然后重写 Prompt。本技能只输出重写后的 Prompt，绝不直接干活。

## When to Use

- 用户明确输入 `sharpen` 或 `/sharpen`。
- 用户已经跑完 `reframe` 或已经想清楚目标，希望在动手前把任务标准拉到顶尖专家水平。
- 用户明确要求先优化、深化 Prompt 并补充验收标准，暂时不要直接执行。

## Steps

1. **克制范围、只挖深度：** 严格遵守「挖深，不变大」(deeper, not bigger)。不擅自增加新需求、新模块或无关扩展，只聚焦把当前目标做得更扎实、更经得起检验。

2. **重写前先回答四个专家问题：** 结合当前任务场景（开发、脚本、内容制作、数据分析或产品策划等），逐项写清：

   - **专家会多做什么：** 该领域顶尖从业者在这里会额外做哪些用户没提、但决定成品质量上限的关键步骤？
   - **最原始的一手材料：** 专家会从哪份最原始的输入材料出发，而不是停留在已经被二手消化过的信息上？
   - **具体方法与工具：** 专家会采用哪些具体的方法、检查手段或工具来落地？
   - **外部客观验收证据：** 除了用户主观感受和 AI 自说自话之外，有什么外部可验证的证据（如实跑命令输出、前后对比数据、校验脚本结果、渲染实测截图等）能证明结果真正做对了？

3. **区分实验决策与人工取舍，重写 Prompt：** 把上述四项浓缩成一段可直接发送的高质量 Prompt，并在 Prompt 中明确要求后续执行者遵守两条原则：

   - **能靠实验定夺的先做原型：** 凡是可以通过小实验、小样本或对比原型验证的技术与实现选型，要求 AI 先实测再基于观察结果给出推荐。
   - **实验定不了的留给用户：** 凡是涉及产品方向、内容调性、审美风格或业务偏好的取舍，明确留给用户决定。

4. **交付即停止：** 清晰展示重写后的 Prompt，等待用户审阅、微调或确认发送。

## Gotchas

- **严禁直接执行任务：** 无论任务看起来多简单，本技能只做专家级诊断与 Prompt 重写，不写业务代码、不改文件、不产出最终成品。
- **前置分流：** 如果用户的原始描述连问题本身都还模糊不清，先提醒用户可先运行 `reframe` 明确概念与术语，再跑 `sharpen`。
