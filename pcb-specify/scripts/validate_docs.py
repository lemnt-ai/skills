#!/usr/bin/env python3
"""按 PCB 工程阶段检查 Markdown 文件和必要标题，不判定工程正确性或批准状态。"""
import argparse
import re
from pathlib import Path

REQUIRED = {
    "specify": {
        "hardware-requirements.md": [
            "目标与范围", "功能需求", "电气需求", "接口需求", "机械需求",
            "验收标准", "需求追踪矩阵", "用户批准",
        ],
        "project-status.md": ["Gate 状态", "风险与问题", "变更记录"],
    },
    "plan": {
        "architecture-document.md": [
            "系统框图", "模块划分", "电源树与负载预算", "接口定义",
            "MCU 引脚分配", "风险与验证计划", "用户批准",
        ],
    },
    "tasks": {"tasks.md": ["任务清单", "依赖与并行", "验收覆盖"]},
    "implement": {"verification.md": ["MCP 执行与回读", "验收证据", "违规与复验", "放行范围与限制"]},
}


def main():
    """逐阶段累计检查，默认沿用原脚本的三份文档。"""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("docs_dir", nargs="?", type=Path, default=Path("docs/pcb"))
    parser.add_argument("--stage", choices=REQUIRED, help="检查至指定阶段，省略时兼容旧版文档")
    args = parser.parse_args()
    files = {}
    for stage, required in REQUIRED.items():
        files.update(required)
        if stage == (args.stage or "plan"):
            break
    if args.stage:
        files["requirement-intake.md"] = ["项目基本信息", "约束、风险与未决事项", "用户确认"]
        if args.stage != "specify":
            files["interface-matrix.md"] = ["接口矩阵", "连接器针脚定义"]

    errors = []
    for name, required in files.items():
        path = args.docs_dir / name
        if not path.is_file():
            errors.append(f"缺少文件：{path}")
            continue
        content = path.read_text(encoding="utf-8")
        headings = re.findall(r"^#{1,6}[ \t]+(.+)$", content, re.MULTILINE)
        for title in required:
            if not any(title in heading for heading in headings):
                errors.append(f"缺少标题：{path} → {title}")
    if errors:
        print("\n".join(errors))
        return 1
    print("文档结构检查通过。未检查内容完整性、工程正确性、MCP 执行结果或用户批准。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
