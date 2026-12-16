# SDD 研发技能 · 软件与 PCB

本仓库提供两组规范驱动开发（Spec-Driven Development，SDD）技能。开发软件用 `cs-*`，设计电路板用 `pcb-*`。两组都从可验证的需求出发，按 **Specify → Plan → Tasks → Implement** 推进。

| 阶段 | 软件开发 | PCB 设计 |
|---|---|---|
| Specify · 定义需求 | [cs-specify](cs-specify/SKILL.md) 创建工作项，明确行为与验收场景 | [pcb-specify](pcb-specify/SKILL.md) 收集板卡约束，编写硬件需求规格书（HRS） |
| Plan · 制定方案 | [cs-plan](cs-plan/SKILL.md) 设计架构、接口和验证策略 | [pcb-plan](pcb-plan/SKILL.md) 制定架构、电源预算、接口矩阵、初步 BOM 和验证计划 |
| Tasks · 拆解任务 | [cs-tasks](cs-tasks/SKILL.md) 检查任务依赖、并行关系和验收覆盖 | [pcb-tasks](pcb-tasks/SKILL.md) 安排原理图、布板、制造准备和样板验证任务 |
| Implement · 实施与验收 | [cs-implement](cs-implement/SKILL.md) 编码、测试、审查并逐项验收 | [pcb-implement](pcb-implement/SKILL.md) 通过 EDA MCP 绘图、布局布线、检查并准备生产文件 |

## 开始使用

按需安装一组或两组技能。将同组的四个目录并排放在技能根目录下（例如 `~/.agents/skills/`），保留目录名和内部文件，确保模板、脚本和跨阶段引用可用。然后在目标项目中调用技能。

新项目从 Specify 开始。已有项目可以直接调用所需阶段，技能会核对已有文档与进度。只想审查时，可直接使用 `$cs-implement` 或 `$pcb-implement`，并说明检查范围和只读要求。

## 软件开发示例

以订单导出为例，依次提出以下请求。

1. `$cs-specify 创建 order-export 工作项。财务可按支付时间导出订单，其他用户不能导出。`
2. `$cs-plan 为 order-export 设计技术方案，说明如何验证未授权请求不会产生导出文件。`
3. `$cs-tasks 拆分 order-export 的开发任务，检查每条验收条件是否有对应任务。`
4. `$cs-implement 按计划实现 order-export，运行测试并逐项报告验收结果。`

新工作项默认保存在 `work-items/<需求名>/`。四个阶段依次生成 `spec.md`、`plan.md`、`tasks.md` 和 `code-summary.md`，由 `state.json` 记录进度。旧工作项沿用原阶段键和文件路径，详见[工作项约定](cs-specify/references/workflow.md)。

## PCB 设计示例

以温湿度采集板为例，每次调用都以当前已批准的版本和范围为准。

1. `$pcb-specify 为温湿度采集板梳理供电、采样精度、接口和安装空间，列出需要我确认的条件。`
2. `$pcb-plan 根据已批准的 HRS 比较器件方案，给出电源预算和接口矩阵，说明如何验证采样精度。`
3. `$pcb-tasks 按已批准的架构拆分任务，区分首板打样前能做的检查和到板后才能做的实测。`
4. `$pcb-implement 使用 KiCad MCP 完成 G3 原理图，回读网络并运行电气规则检查，提交审查结果后等待批准。`

PCB 文档默认保存在 `docs/pcb/`，由 [project-status.md](pcb-specify/templates/project-status.md) 记录板卡版本、审批与阻塞项。

| 工程阶段 | 主要交付物 |
|---|---|
| G0 需求收集、G1 需求确认 | `requirement-intake.md`、`hardware-requirements.md` |
| G2 架构确认 | `architecture-document.md`、`interface-matrix.md` |
| G2 获批后拆解任务 | `tasks.md`，沿用 G2 批准记录 |
| G3 原理图、G4 布局布线、G5 制造发布 | 原生 EDA 工程、检查报告、生产文件及 `verification.md` |

**实际绘图和布线需要连接 [KiCad MCP](pcb-implement/references/kicad-mcp.md) 或 [嘉立创 EDA 专业版 MCP](pcb-implement/references/jlceda-mcp.md)。** 每批修改保存后都要回读设计对象。连接不可用时暂停相关写入，仍可整理需求和审查已有文档。

G0–G5 各阶段均需核实交付物，并取得用户对相应版本和范围的明确批准。首板获准打样后，尚未执行的样板测试仍标为待测。量产放行需另行核对实测证据，详见[工程阶段与追踪约定](pcb-specify/references/engineering-gates.md)。

### 检查 PCB 文档结构

若技能安装在 `~/.agents/skills/`，可从目标项目根目录运行以下命令，检查截至 Plan 阶段所需的文档和标题。

```bash
python3 ~/.agents/skills/pcb-specify/scripts/validate_docs.py docs/pcb --stage plan
```

`--stage` 可选 `specify`、`plan`、`tasks` 或 `implement`。[校验脚本](pcb-specify/scripts/validate_docs.py)只检查文档结构。工程正确性、MCP 执行结果和用户批准需分别核实。

## 变更与验收

每条需求都要能追溯到验收条件、任务和验证证据。需求改变时，先更新规范，再复核受影响的设计、任务与测试。若实现偏离已确认的规范，保留原验收标准，修复后重新验证。
