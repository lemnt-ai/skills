# KiCad MCP 执行指引

使用 `kicad` 服务（工具前缀 `mcp__kicad__`）。下列是已知工具短名，执行时查询当前会话的参数、单位和返回结构。缺少某工具时可发现同服务的等价能力。

1. **连接**。先调用 `get_backend_state` 核对后端、实时状态、工程与板文件路径、dirty 和磁盘外部变更。无已加载板不等于服务故障。确认不会丢失未保存修改后才用 `open_project`、`open_board` 或获准新建时用 `create_project`。非实时后端不代表编辑器已同步。核对库、当前规则和目标版本。
2. **G3**。查 `get_symbol_info`、`list_symbol_pins`，用 `add_schematic_component` 放置器件。先以 `get_schematic_pin_locations` 定位引脚，再用 `add_schematic_wire` 连线。检查端点吸附和悬空，回读 `list_schematic_nets`、`get_wire_connections`。保存后用 `check_schematic_legibility` 和 `run_erc`，核对网表及违规对象。
3. **G4**。已有板用 `sync_schematic_to_board`，新板可用 `create_board_from_schematic` 完成创建与同步。先核对 `get_component_list`、`get_nets_list`、`get_design_rules`、`get_stackup`，再操作板框及 `move_component`、`rotate_component`。核对焊盘和网络后，命名焊盘间优先用 `route_pad_to_pad`，约束路径按需用 `route_trace`、`add_via`、`route_differential_pair`。自动布线先查 `check_freerouting`，不得覆盖既有关键布线。
4. **验证**。铺铜后 `refill_zones`，用 `save_board` 或 `save_project` 保存，不强制覆盖外部修改。通过 `query_traces`、`get_ratsnest`、`get_board_2d_view` 核对几何与连接，运行 `run_drc` 核查未连项、规则和适用的原理图一致性。任何返回中的失败、异常或报告缺失都需单独处理。
5. **G5**。确认已保存文件与批准版本一致后使用 `export_gerbers`、`export_drill`、`export_bom`、`export_pos` 等。核对实际生成路径、层、数量及可读内容。
