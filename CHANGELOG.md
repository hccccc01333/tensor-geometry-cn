# Changelog

All notable changes to this repository are documented in this file.
The format follows [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/).

## [Unreleased]

### Planned

- 对所有初稿章节逐条核对原始论文的定理编号、版本与证明范围；
- 为第二卷 第 3–4 章实现“共享指标三角形”交互实验；
- 为已写章节补全可运行的 Python / SymPy / SageMath 实验；
- 生成收录全部 53 章的 PDF（当前仍为 17 页样章预览）；
- 加入更多可编译的 Lean 4 形式化片段。

## [0.2.0] - 2026-12-17

### Added

- 完成六卷 53 章初稿：第一卷 第 1–2 章为样章，其余 51 章为八模块初稿。
- 覆盖 ETG、ATG、AC、SAC 及 Family 379–385 的 23 篇官方论文的应用导读。
- 新增每章“数学直觉 / 可视化 / 严格定义 / 推导 / 实验 / 形式化 / 习题 / 论文对照”结构。
- 更新首页、卷首导读、目录状态、学习路线与贡献流程。

### Changed

- VitePress 构建、Python 与 TypeScript 测试、仓库一致性检查适配 53 章初稿。
- 更新 GitHub Actions 版本与 Dependabot 分组。

### Status

- 51 章仍为初稿（status: draft），数学证明与来源未完成逐条审校；
- 大量研究性内容明确标注“论文声明 / 待核”，不构成独立验证；
- 第三方再发行许可仍在逐项核验。

## [0.1.0] - 2026-12-16

### Added

- Renamed and rebuilt the repository as `tensor-geometry-cn`: 《张量几何：从入门到前沿》.
- 六卷 53 章目录、章节占位页、卷首导读与编写规范。
- 第一卷 第 1–2 章样章（严格定义、推导、图示、例题、习题详解）。
- VitePress + KaTeX 中文教材站点与 GitHub Pages 工作流。
- 交互实验：二阶张量收缩（可调维度、逐步求和、运算次数）。
- Python 标准库实验、单元测试与仓库一致性检查脚本。
- 最小 Lean 4 定义/引理与验证范围说明。
- 由样章 Markdown 生成的 17 页 PDF 预览版。
- 来源登记体系、BibTeX、访问日志、许可与再发行政策。
- Issue / PR 模板、Dependabot、行为准则、引用文件。

### Status

- 51 章仍为目录占位；PDF 尚未构建；第三方许可仍在逐项核验。

[0.1.0]: https://github.com/hccccc01333/tensor-geometry-cn/releases/tag/v0.1.0
[0.2.0]: https://github.com/hccccc01333/tensor-geometry-cn/releases/tag/v0.2.0
