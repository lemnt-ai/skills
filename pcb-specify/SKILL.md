---
name: pcb-specify
description: >-
  PCB 规范驱动开发的 Specify 阶段。用于启动新板、澄清硬件需求、改版范围和验收标准、编写硬件需求规格书（HRS）或查看板卡进度。
  选型与架构用 pcb-plan，拆任务用 pcb-tasks，已有原理图或 PCB 的专项审查用 pcb-implement。
---

# Specify · 确定板卡需要满足的条件

先读[工程阶段与追踪约定](references/engineering-gates.md)。以已批准的硬件需求规格书为行为和约束依据，沿用项目现有文档位置，默认使用目标项目的 `docs/pcb/`。

## 定位项目

用户要求完整开发时按本阶段 → [pcb-plan](../pcb-plan/SKILL.md) → [pcb-tasks](../pcb-tasks/SKILL.md) → [pcb-implement](../pcb-implement/SKILL.md) 依次加载，实际绘制和布线必须使用 KiCad 或 JLCEDA MCP。

只读检查板号、版本、已有需求、EDA 工程和批准记录。只查进度时列出当前阶段、依据、缺失材料、阻塞和下一步，不创建文档。新项目使用[项目状态模板](templates/project-status.md)。改版时先对照已批准版本展示变更及影响，复用已有编号。

## G0 · 需求收集

按[澄清规则](references/clarification-rules.md)和[收集表](templates/requirement-intake.md)整理产品用途、使用场景、必需与排除功能、电源及负载、接口、机械与环境、制造、成本、合规和测试条件。

只问会改变设计或验收的缺口。例如“电池供电”尚不能确定输入范围，应先查明电池配置、是否板载充电及负载峰值。明确区分用户指定器件与候选方案。冲突时列出来源、取舍和影响，未确认参数保留 TBD。

交付 `requirement-intake.md`、风险和待决事项。阻塞项关闭或从当前范围明确排除，且用户批准该版 G0 后再进入 G1。

## G1 · 建立可验证规范

按[HRS 模板](templates/hardware-requirements.md)生成 `hardware-requirements.md`。

1. 每条 REQ 定义单一可观察要求、来源、理由和优先级。写清适用条件、单位和允许范围，明确本次不做的功能。
2. 每个 AC 指向 REQ，说明在何种输入、负载或环境下执行什么检查，在哪里测、如何判断通过。覆盖正常、边界和适用的失败场景。区分生产文件放行前可验证的条件与获得样板后才能实测的条件。
3. 建立追踪矩阵。每项范围内的 REQ 至少有一条 AC，尚无实现和证据的列保留待补，不能代填测量结果。列明非阻塞 TBD 的责任人、关闭阶段与影响。
4. 核对需求与验收无冲突，提交版本、范围和风险供批准。记录批准后交给 `pcb-plan`，本阶段不创建原理图或布局布线。
