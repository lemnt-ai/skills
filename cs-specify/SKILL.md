---
name: cs-specify
description: >-
  SDD 规范驱动开发的 Specify 阶段。用于启动新需求、澄清或修改业务行为、编写用户故事和验收规范 spec.md，
  以及通过 cs 或 Code Superpowers 查看工作项与进度。技术方案、拆任务和编码分别交给 cs-plan、cs-tasks、cs-implement。
---

# Specify · 定义做什么和为什么

先读[工作项约定](references/workflow.md)，以已确认的规范作为后续计划、任务、实现和验收的行为依据。

## 1. 选择工作项

- **查询**。输入 `cs` 或查看进度时，简述 Specify → Plan → Tasks → Implement，扫描项目的 `work-items/*/state.json`。列出编号、需求、当前阶段、更新时间与下一步。单项异常单独说明，空列表不建目录。选择编号时沿用上次列表。
- **新建**。从描述提出小写 kebab-case 名称，确认名称、简述和路径后创建 `work-items/<需求名>/`。重名时选择继续原项或换名，保留原进度。按下例写入 `state.json`，替换示例值与时间。
- **变更**。先读原规范和相关实现证据，列出行为差异、受影响的验收编号及需复验的范围，未变部分保留。仅技术方案调整转至 `cs-plan`。

```json
{
  "requirement": {
    "name": "order-export",
    "description": "按时间导出订单",
    "createdAt": "<ISO 8601>",
    "updatedAt": "<ISO 8601>"
  },
  "phases": {
    "specify": {"status": "pending", "output": "spec.md"},
    "plan": {"status": "pending", "output": "plan.md"},
    "tasks": {"status": "pending", "output": "tasks.md"},
    "implement": {"status": "pending", "output": "code-summary.md"}
  }
}
```

## 2. 消除歧义

从用户描述、工单、已有规范和项目现状提取事实。只追问会改变范围、业务规则或验收结论的缺口。区分现状、用户要求与建议。性能目标需明确测量场景、指标与阈值，缺陷需有复现条件、实际及期望结果。未决项标记 `[待确认]`，不虚构数值、权限或默认行为。

## 3. 编写和验收规范

项目有 `templates/requirement_template.md` 时映射到相应章节，否则按以下结构编写。

1. **背景与目标**。说明痛点、受益者及成功标准。
2. **用户故事与边界**。按“作为谁，希望做什么，以便获得什么结果”描述，列明本次范围、明确排除项和理由。
3. **行为要求**。以 `R-01` 等编号定义输入、输出、业务规则、权限、异常及适用的非功能要求。记录用户明确指定的约束，技术选型留给 Plan。
4. **验收场景**。每条 `AC` 关联需求编号，用 Given / When / Then 说明前置条件、操作和可观察结果。覆盖主路径、关键边界和失败场景，足以直接写成测试或可复现的检查步骤。

| 验收 | 需求 | Given | When | Then |
|---|---|---|---|---|
| AC-02 | R-01 | 已登录的非财务用户 | 请求导出订单 | 拒绝请求，且不创建导出文件 |

检查每条需求有场景、每个场景有明确判据且不相互矛盾。展示草稿，影响实现或验收的疑问解决且用户确认后保存规范，核实并完成 Specify，下一步为 `cs-plan`。
