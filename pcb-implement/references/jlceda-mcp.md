# 嘉立创 EDA 专业版 MCP 执行指引

使用 `jlceda` 服务（工具前缀 `mcp__jlceda__`）。每次接入先调用 `LCEDA_Pro_help({})`。按需用 `LCEDA_Pro_discover` 查命令，再用 `LCEDA_Pro_help({path})` 核对入参。以下路径通过 `LCEDA_Pro_call` 执行，API 类名用于查询文档，不直接当成 MCP 工具名。

1. **连接**。用 `{"path":"doctor"}` 检查 `data.connected` 和版本信息。若未连接，说明需恢复编辑器桥接，不尝试写入。用 `session.list` 将工程路径与会话 ID 对应，必要时用 `open` 打开获准工程。固定目标会话，核实当前文档类型、页、板与就绪状态，不能只凭窗口标题选择。
2. **查 API**。用 `doc.api` 查询当前版本的类、方法、参数、坐标单位和结果结构，例如 `{"path":"doc.api","input":{"className":"PCB_PrimitiveLine","methodName":"create"}}`。用 `invoke` 在选定的 `session` 内调用已核实的编辑器 API。检查每步实际返回值和对象 ID，顶层 `ok:true` 只说明调用执行。
3. **G3**。查询 `SCH_PrimitiveComponent` 的放置与引脚读取方法，按引脚端点用 `SCH_PrimitiveWire.create` 连线。用 `SCH_Document.save` 保存，回读图元和 `SCH_Netlist.getNetlist`，运行 `SCH_Drc.check`。按实际检查范围报告，缺少的电气检查单列。
4. **G4**。核实 `PCB_Document.importChanges` 的同步方向和范围，审查差异后同步。通过 `PCB_PrimitiveComponent` 核实焊盘并定位，使用 `PCB_PrimitiveLine`、`PCB_PrimitiveVia` 等在正确网络和层上写入。自动任务须核对 `getAutoJobStatus` 和最终结果。保存后回读图元、网络及 `PCB_Document.getRatlines`，确认飞线计算完成，检查 `PCB_Drc.checkDetailed` 的实际违规与范围。
5. **G5**。按需查 `PCB_ManufactureData` 的 `getGerberFile`、`getBomFile`、`getPickAndPlaceFile`。检查导出实际内容、钻孔和文件清单。不能用格式检查替代电气检查或布线回读。
