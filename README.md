<div align="center">
  <img src="figures/banner.svg" alt="张量几何：从入门到前沿" width="100%">
</div>

# 张量几何：从入门到前沿

**Tensor Geometry: From Foundations to Frontiers**

[![Docs](https://img.shields.io/badge/在线教材-hccccc01333.github.io-2457d6)](https://hccccc01333.github.io/tensor-geometry-cn/)
[![CI](https://github.com/hccccc01333/tensor-geometry-cn/actions/workflows/ci.yml/badge.svg)](https://github.com/hccccc01333/tensor-geometry-cn/actions/workflows/ci.yml)
[![VitePress](https://img.shields.io/badge/site-VitePress%20%2B%20KaTeX-646cff)](https://vitepress.dev/)
[![Lean 4](https://img.shields.io/badge/formalization-Lean%204-0f172a)](lean/README.md)
[![License: content CC BY 4.0](https://img.shields.io/badge/content-CC%20BY%204.0-4c956c)](LICENSE-CONTENT)
[![License: code MIT](https://img.shields.io/badge/code-MIT-3b82f6)](LICENSE)

[**在线阅读**](https://hccccc01333.github.io/tensor-geometry-cn/) ·
[**样章**](https://hccccc01333.github.io/tensor-geometry-cn/01-tensor-spectrum/01-what-is-a-tensor.html) ·
[**交互实验**](https://hccccc01333.github.io/tensor-geometry-cn/experiments/) ·
[**PDF 样章预览**](textbook/public/downloads/tensor-geometry-cn-preview-v0.1.pdf) ·
[**资料体系**](https://hccccc01333.github.io/tensor-geometry-cn/sources/) ·
[**贡献指南**](CONTRIBUTING.md)

---

> [!IMPORTANT] 当前是初稿阶段，不是经过同行审查的完稿教材
> 六卷 53 章现在都有八模块初稿：**第一卷 第 1–2 章为样章**，其余 51 章为 `draft` 初稿。
> 初稿已整理定义、定理陈述、证明路线与来源表，但大量研究性证明仍是论文声明/结构导读，
> 尚未完成逐条数学审校与形式化核对。本仓库不是 OpenAI 官方项目；不构成对任何研究预印本结论的独立验证。

## 项目定位

一套面向 OpenAI 张量几何研究体系的**中文交互式开源教材**。它融合：

- OpenAI 原始论文、官方目录与 Lean 形式化文档；
- 英文导论 *Arithmetic Tensor Geometry Done Right*；
- 日英交互教材、数学社区修订、视频讲解；
- 张量、凸几何、代数数论、解析数论与形式化数学的经典参考。

**不做**：通用数学教育平台、AI 导师、聊天机器人、LLM API 集成、数据库或后端服务。
整个项目只做好一件事：把新提出的张量几何数学框架，整理成系统、严谨、易学、具有现代交互体验的中文教材。

## 教材目录

| 卷 | 名称 | 教学目标 | 章数 | 状态 |
| ---: | --- | --- | ---: | --- |
| 1 | [张量与渐近谱](textbook/01-tensor-spectrum/index.md) | 补齐理解新理论所需的数学基础 | 8 | 第 1–2 章样章；第 3–8 章初稿 |
| 2 | [欧氏张量几何（ETG）](textbook/02-euclidean-tensor-geometry/index.md) | 理解几何谱、共享指标与几何成本 | 9 | 全部初稿 |
| 3 | [算术张量几何（ATG）](textbook/03-arithmetic-tensor-geometry/index.md) | 理解算术误差、整除性与算术逼近 | 9 | 全部初稿 |
| 4 | [阿代尔比较（AC）](textbook/04-adelic-comparison/index.md) | 理解局部域、整体域与比较理论 | 8 | 全部初稿 |
| 5 | [同时阿代尔比较（SAC）](textbook/05-simultaneous-comparison/index.md) | 理解多重算术约束下的理论推广 | 6 | 全部初稿 |
| 6 | [数学应用与研究前沿](textbook/06-applications/index.md) | 阅读 OpenAI 相关论文及其证明 | 13 | 全部初稿 |

完整章目见[教材总目录](textbook/00-introduction/curriculum.md)或站点目录页。
**章名是拟定标题**；正式写作时按原始论文的定义、定理与适用条件重新核定，不把研究主题直接当作已成立的数学结论。

## AI 时代教材的写法

每一章采用统一八模块结构，而不是堆砌 AI 功能：

| 模块 | 内容 |
| --- | --- |
| 01 数学直觉 | 为什么需要这个概念？解决什么问题？ |
| 02 可视化理解 | 几何图形、张量网络、可交互 Vue 实验 |
| 03 严格数学定义 | 公式、符号、假设与适用范围 |
| 04 逐步数学推导 | 不跳过关键步骤，说明每一步依据 |
| 05 可执行实验 | Python（后续加 SymPy / SageMath） |
| 06 形式化证明 | Lean 4 代码与实际验证范围 |
| 07 例题与习题 | 基础计算 → 概念辨析 → 研究级思考 |
| 08 原始论文对照 | 论文、章节、定理编号、版本与勘误 |

当前样章已经演示：严格定义与推导、SVG 数学图示、可交互张量收缩实验、纯标准库 Python 实验与测试、最小 Lean 4 定义验证、章节习题详解、来源对照表。

## 现在能看什么

| 入口 | 说明 |
| --- | --- |
| [第 1 章 张量是什么](textbook/01-tensor-spectrum/01-what-is-a-tensor.md) | 多重线性定义、坐标、秩、简单张量、图示、Lean 最小示例 |
| [第 2 章 张量积与张量收缩](textbook/01-tensor-spectrum/02-tensor-product-contraction.md) | 泛性质、指标收缩、矩阵乘法；内嵌交互实验 |
| [实验总览](textbook/experiments/index.md) | 调整 $i,j,k$ 维度，逐步执行矩阵收缩，观察运算次数 |
| [PDF 样章预览](textbook/public/downloads/tensor-geometry-cn-preview-v0.1.pdf) | 仅含已完成样章的 17 页 PDF，用于演示版式；不是完稿教材 |
| [资料体系](textbook/sources/index.md) | 官方论文家族 379–385、核心教材、经典文献、访问记录 |
| [编写规范](textbook/00-introduction/writing-guide.md) | 多源融合流程、确定性标签、质量红线、检查清单 |
| [术语库](textbook/glossary/index.md) | 中英文术语、符号与状态 |
| [勘误与已知问题](textbook/errata/index.md) | 草稿缺口与上游链接访问日志 |

## 仓库结构

```text
tensor-geometry-cn/
├── README.md
├── LICENSE                 # 代码与配置：MIT
├── LICENSE-CONTENT         # 原创文字与图示：CC BY 4.0
├── NOTICE                  # 第三方来源与许可说明
├── textbook/               # 六卷教材 Markdown、导读、站点内容源
│   ├── 00-introduction/
│   ├── 01-tensor-spectrum/
│   ├── 02-euclidean-tensor-geometry/
│   ├── 03-arithmetic-tensor-geometry/
│   ├── 04-adelic-comparison/
│   ├── 05-simultaneous-comparison/
│   └── 06-applications/
├── sources/                # 参考资料库：登记、访问日志、BibTeX、阅读笔记
├── experiments/
│   ├── interactive/        # Vue 交互实验与 TypeScript 计算核心
│   └── python/             # 可执行 Python 实验
├── lean/                   # Lean 4 形式化与验证范围
├── figures/                # 图源文件
├── exercises/              # 习题册与详解
├── references/             # 文献阅读路线与引用说明
├── glossary/               # 术语库（YAML）与校译记录
├── errata/                 # 勘误、已知问题
├── website/                # VitePress 配置、主题与自定义 Vue 组件
├── tests/                  # Python 测试与结构校验
├── scripts/                # 章节生成辅助、检查仓库结构等工具
└── .github/                # CI、Pages、Issue / PR 模板、Dependabot
```

> `sources/` 只保存链接、书目信息、阅读笔记与 BibTeX。**不归档**受再发行限制的第三方 PDF、截图或大段原文。

## 本地开发

要求：Node.js ≥ 20、pnpm ≥ 10、Python ≥ 3.11（测试只用标准库）。Lean 4 为可选，用于验证 `lean/`。

```bash
pnpm install
pnpm dev          # 本地预览站点
pnpm build        # 构建静态站点到 website/.vitepress/dist
pnpm test         # Python 实验测试
pnpm test:ts      # 交互实验 TypeScript 核心测试（Node 24）
pnpm check        # 仓库结构、catalog 与章节一致性检查
```

单独运行 Python 实验：

```bash
python experiments/python/tensor_basics.py
python experiments/python/tensor_contraction.py
```

Lean 4（示例验证范围见 [lean/README.md](lean/README.md)）：

```bash
cd lean
lake build
```

## 来源、许可与核对

- 本仓库原创文字、图示与教材内容：**CC BY 4.0**（`LICENSE-CONTENT`）；
- 代码、交互实验、Lean 文件、站点配置：**MIT**（`LICENSE`）；
- 第三方来源保留其原有许可。英文导论的再发行许可、社区网站与交互教材的许可仍在逐项核验；未确认前只链接与引用，不再发行原文。
- 详细规则与核对记录：[NOTICE](NOTICE)、[资料与许可](textbook/00-introduction/sources-and-licenses.md)、[sources/README.md](sources/README.md)。

## 如何贡献

从 [CONTRIBUTING.md](CONTRIBUTING.md) 开始。当前最需要：

1. 原始论文/Lean 文档的版本与定理编号核对；
2. 第二至六卷章节的开篇撰写与审校；
3. 交互实验与 Python / SymPy / SageMath 实验；
4. Lean 4 形式化（只提交可编译、范围明确的代码）；
5. 中英文术语统一与错别字/链接修复。

## 引用

见 [CITATION.cff](CITATION.cff) 与 [references/README.md](references/README.md)。正式引用时请同时引用所用的原始论文与英文导论。

---

**当前版本**：v0.2.0（53 章初稿，2026-12-17）  
**仓库**：<https://github.com/hccccc01333/tensor-geometry-cn>  
**站点**：<https://hccccc01333.github.io/tensor-geometry-cn/>
