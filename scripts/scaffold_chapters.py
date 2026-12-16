#!/usr/bin/env python3
"""Create placeholder chapter pages for catalog entries that do not exist yet.

This script is idempotent: it never overwrites an existing chapter file.
It is intentionally conservative—placeholders contain no mathematical claims.

Run from the repository root:
    python scripts/scaffold_chapters.py
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "website" / "catalog.json"
TEXTBOOK = ROOT / "textbook"

MODULES = [
    ("数学直觉", "为什么需要本章的概念？它解决什么问题？"),
    ("可视化理解", "准备使用的图、交互组件或张量网络图。"),
    ("严格数学定义", "定义、假设、符号与适用范围。"),
    ("逐步数学推导", "关键命题、证明与每一步依据。"),
    ("可执行实验", "Python / SymPy / SageMath 代码与可复现输出。"),
    ("形式化证明", "Lean 4 代码、版本与验证范围。"),
    ("例题与习题", "基础计算、概念辨析到研究级思考题。"),
    ("原始论文对照", "论文、章节、定理编号、版本与核对状态。"),
]


def placeholder(volume: dict, chapter: dict) -> str:
    module_lines = "\n".join(
        f"{index}. **{title}**：{detail}" for index, (title, detail) in enumerate(MODULES, 1)
    )
    return f"""---
title: "第 {chapter['number']} 章 {chapter['title']}"
volume: {volume['number']}
chapter: {chapter['number']}
status: planned
sources: []
verifiedAgainst: []
---

# 第 {chapter['number']} 章 {chapter['title']}

> [!WARNING] 编写状态：目录占位（待核）
> 本章目前只有目录占位。标题来自编写大纲，属于**拟定标题**，需根据原始论文中的定义、定理与适用条件核定后再开始写作。

## 本章在全书中的位置

- **所属卷**：第 {volume['number']} 卷 · {volume['title']}
- **卷教学目标**：{volume['goal']}
- **前置章节**：待按实际依赖登记
- **主要来源**：待按原始论文、英文导论与经典文献逐项登记

## 计划模块

按[编写规范](/00-introduction/writing-guide)的八个模块组织：

{module_lines}

## 开始撰写前必须完成

- [ ] 核对原始论文的标题、版本（日期/commit）、章节与定理编号；
- [ ] 比较至少一个 S 级或 A 级来源的表述，记录差异；
- [ ] 登记 Lean 形式化文档覆盖的确切命题（如存在）；
- [ ] 检查社区修订与勘误；
- [ ] 登记术语与记号冲突；
- [ ] 明确本章是否包含研究性声明，以及本教材的核对范围。

> [!NOTE]
> 占位页不包含任何数学结论。请勿把目录标题当作已核定的定理名称或研究结果引用。
"""


def main() -> None:
    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    created: list[Path] = []
    for volume in catalog["volumes"]:
        directory = TEXTBOOK / volume["dir"]
        directory.mkdir(parents=True, exist_ok=True)
        for chapter in volume["chapters"]:
            path = directory / f"{chapter['number']:02d}-{chapter['slug']}.md"
            if path.exists():
                continue
            path.write_text(placeholder(volume, chapter), encoding="utf-8")
            created.append(path)
    print(f"created {len(created)} placeholder(s)")
    for path in created:
        print(" ", path.relative_to(ROOT).as_posix())


if __name__ == "__main__":
    main()
