---
title: 参与贡献
description: 如何参与《张量几何：从入门到前沿》的编写、翻译、审校、代码与形式化。
---

# 参与贡献

本教材欢迎以下类型的贡献：

- **内容编写**：按八模块结构撰写待写章节；
- **数学审校**：核对定义、定理、证明步骤与量词；
- **来源核对**：登记论文版本、定理编号、Lean 覆盖范围与许可；
- **交互与可视化**：实现能解释数学关系的实验，而不是装饰动画；
- **Python / SymPy / SageMath 实验与测试**；
- **Lean 4 形式化**；
- **术语与翻译**：统一中英文术语；
- **勘误与链接修复**。

完整规则见仓库根目录的 `CONTRIBUTING.md` 与[编写规范](/00-introduction/writing-guide)。

## 开始之前

1. 确认你要改的章节/文件，避免与其他贡献者重复；
2. 先在本仓库开 Issue：说明来源、当前问题与拟修改范围；
3. 内容修改必须附**原始来源**（论文标题、版本、定理号）或明确的“教学性解释”标记；
4. 不要提交受版权限制的 PDF、截图、长篇原文或译文。

## 本地开发

```bash
pnpm install
pnpm dev          # 启动 VitePress 开发服务器
pnpm build        # 构建静态站点
python -m unittest discover -s tests -v
python scripts/check_repo.py
```

## 提交前检查

- `pnpm build` 通过；
- Python 测试通过；
- 新链接的访问日期与状态已登记；
- Lean 代码通过 `lake build`（如涉及）；
- 新增术语已写入 `glossary/terms.yaml`；
- 如改动目录，更新 `website/catalog.json` 并运行 `python scripts/scaffold_chapters.py`；
- 未把“待核”内容写成确定结论。

## 行为准则与许可

参与即表示同意遵守仓库根目录的 `CODE_OF_CONDUCT.md`，并同意：

- 文字与教学材料以 CC BY 4.0 发布；
- 代码、实验与站点配置以 MIT 发布。

第三方内容的许可必须单独确认。贡献者应保证自己有权提交所贡献的内容，并按要求署名。
