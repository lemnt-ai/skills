# SDD 研发技能

这四个技能按规范驱动开发（Spec-Driven Development，SDD）组织研发工作。采用规范锚定模式，已确认的规范定义预期行为，技术计划、任务和测试随规范同步更新。

| 阶段 | 技能 | 用途 | 默认产物 |
|---|---|---|---|
| Specify | [cs-specify](cs-specify/SKILL.md) | 创建、查看工作项，明确需求与验收条件 | `spec.md` |
| Plan | [cs-plan](cs-plan/SKILL.md) | 制定技术方案和验证策略 | `plan.md` |
| Tasks | [cs-tasks](cs-tasks/SKILL.md) | 分解任务，检查依赖和验收覆盖 | `tasks.md` |
| Implement | [cs-implement](cs-implement/SKILL.md) | 编码、测试、审查、验收和按需复盘 | `code-summary.md` |

## 使用方式

将四个技能目录一起放在同一个技能根目录下，保留各自的 `references/` 和相对路径。它们共用[工作项约定](cs-specify/references/workflow.md)，可按阶段单独调用。

以订单导出为例，在目标项目中依次提出以下请求。

1. `$cs-specify 创建 order-export 工作项。财务可按支付时间导出订单，其他用户不能导出。`
2. `$cs-plan 为 order-export 设计技术方案，说明如何验证未授权请求不会产生导出文件。`
3. `$cs-tasks 拆分 order-export 的开发任务，检查每条验收条件是否有对应任务。`
4. `$cs-implement 按计划实现 order-export，运行测试并逐项报告验收结果。`

工作项保存在目标项目的 `work-items/<需求名>/` 中，进度由 `state.json` 记录。已有工作项沿用原阶段键和文档路径，无需重命名。

## 变更与验收

每条需求（R）关联验收场景（AC），任务（T）关联其覆盖的场景，交付时记录测试命令、预期和实测结果。行为改变时先更新规范，再复核受影响的计划、任务和实现。仅实现偏离规范时，先复现问题，再修复并回归验证。
