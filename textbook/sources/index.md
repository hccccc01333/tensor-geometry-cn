---
title: 资料体系
description: 原始论文、核心教材、社区修订、经典文献与视频资料的登记与核对状态。
---

# 资料体系

> [!IMPORTANT] 核对日期与原则
> 本页最后核对：**2026-12-16**。研究预印本和社区材料更新很快，引用前请重新查看。
> 本教材采用“多源融合、原始论文优先”的原则：任何教学性简化都不能覆盖原始论文的定义与假设。

## 一、OpenAI 官方原始资料

### 入口

| 资料 | 地址 | 说明 / 核对状态 |
| --- | --- | --- |
| OpenAI math 官方仓库 | [github.com/openai/math](https://github.com/openai/math) | README 称材料为 *raw research data*；并非全部有 Lean 形式化；仓库许可显示 Apache-2.0 |
| 论文总目录 | [CONTENTS.md](https://github.com/openai/math/blob/main/CONTENTS.md) | 论文家族目录；按 family 编号组织 |
| 更新历史 | [history.md](https://github.com/openai/math/blob/main/history.md) | 必须逐章追踪版本与修订 |
| 全部预印本 | [preprints](https://github.com/openai/math/tree/main/preprints) | 每篇论文含 PDF、源码与引用信息 |
| Lean 形式化 | [lean](https://github.com/openai/math/tree/main/lean) | 形式化覆盖范围需查看对应 family 文档 |

### 与本教材六卷直接相关的论文家族

| 家族 | 主题 | 主要论文 | Lean 文档 |
| --- | --- | --- | --- |
| 379 | 欧氏张量几何：复杂度与组合应用 | *Euclidean geometry in the asymptotic spectrum of tensors*；矩阵乘法、傅里叶变换、整数乘法、Valiant 层级、向日葵等 7 篇 | [379.md](https://github.com/openai/math/blob/main/lean/docs/379.md) |
| 382 | 算术张量几何、周期与超越性 | *Arithmetic tensor geometry*；*Adelic comparison for tensors and Hodge filtrations*；*Monodromy and algebraic relations among periods*；Schanuel、Mumford–Tate、奇 ζ 值、Leopoldt–Gross–Kuz'min、$p$-adic Schanuel 共 8 篇 | [382.md](https://github.com/openai/math/blob/main/lean/docs/382.md) |
| 383 | 丢番图问题 | *The abc conjecture*；Vojta 猜想与 strong Bombieri–Lang；Effective Zilber–Pink 共 3 篇 | [383.md](https://github.com/openai/math/blob/main/lean/docs/383.md) |
| 384 | 解析数论应用 | *The extended Riemann hypothesis for Dedekind zeta functions* | [384.md](https://github.com/openai/math/blob/main/lean/docs/384.md) |
| 385 | Beal 猜想与强力数进展 | *Beal's conjecture and primes of order three*；*The Erdős–Mollin–Walsh conjecture and gaps in powerful progressions*；*Simultaneous adelic comparison and arithmetic tensor geometry*；*Absolute spectral height inequalities on the projective line* 共 4 篇 | [385.md](https://github.com/openai/math/blob/main/lean/docs/385.md) |

上述五个家族合计 23 篇论文（依据对应 Lean 文档中的论文列表统计）。后续官方目录若增补，将记录在 `sources/README.md` 的变更日志中。

### 第二至五卷的核心论文入口

| 卷 | 论文 | 目录 |
| --- | --- | --- |
| 第二卷 | *Euclidean geometry in the asymptotic spectrum of tensors* (2026-11-24) | [论文目录](https://github.com/openai/math/tree/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026) |
| 第三卷 | *Arithmetic tensor geometry* (2026-12-11) | [论文目录](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026) |
| 第四卷 | *Adelic comparison for tensors and Hodge filtrations* (2026-12-11) | [论文目录](https://github.com/openai/math/tree/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026) |
| 第五卷 | *Simultaneous adelic comparison and arithmetic tensor geometry* (2026-12-14) | [论文目录](https://github.com/openai/math/tree/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026) |
| 第五卷 | *Absolute spectral height inequalities on the projective line* (2026-12-14) | [论文目录](https://github.com/openai/math/tree/main/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026) |

## 二、核心教材与导读（S / A 级）

| 资料 | 借鉴内容 | 优先级 | 核对状态 |
| --- | --- | --- | --- |
| [Arithmetic Tensor Geometry Done Right](https://perelmanai.github.io/atg/book.pdf) | 教材结构、定义、证明、例题、习题（125 页，2026-12-15 版） | S | 已打开核对；再发行许可待核，不随仓库分发 |
| [Tensor Geometry: From Asymptotic Spectrum to Number Theory](https://unaoya.github.io/tensor-geometry/) | 教学顺序、数学直觉、交互实验；日英双语 | S | 站点可访问；内容与许可待逐项核 |
| [OpenAIMath1212](https://unaoya.github.io/OpenAIMath1212/) | 早期教学内容与交互实验 | S | 可访问，页面指向 tensor-geometry；许可待核 |
| [OAI Math Revised](https://mathcommunity.github.io/oai-math-revised/) | 证明修订、数学勘误、理论关联 | S | 站点可访问；具体修订需逐条对照原论文 |
| [ettuge 教材导读](https://vwulf.github.io/ettuge/Deep-Dives/textbooks/arithmetic-tensor-geometry-done-right.html) | 章节解读与知识总结 | A | 可访问；内容与许可待核 |
| [GCL Mathematics Programme](https://grandchallenge.ai/MATH-PROGRAMME/MATHEMATICAL-DEVELOPMENTS/) | 研究综述与理论发展 | A | **2026-12-16 访问返回 404**；待查找新地址 |
| [Arithmetic Tensor Geometry Explained（视频）](https://www.youtube.com/watch?v=zA9qnQg5RRU) | 数学直觉、可视化表达 | A | 仅登记链接；未审看 |
| [MathVis 张量几何讲解（视频）](https://www.youtube.com/watch?v=Z-GIyhtBDjA) | 数学推导与理论导读 | A | 仅登记链接；未审看 |

## 三、经典数学参考（按需取用）

| 领域 | 参考 | 在本教材中的用途 |
| --- | --- | --- |
| 线性代数 | Axler, *Linear Algebra Done Right* | 线性映射、基与坐标的简洁约定 |
| 多重线性代数 | Greub, *Multilinear Algebra* | 张量积、对偶与多重线性映射 |
| 张量理论 | Landsberg, *Tensors: Geometry and Applications* | 张量秩、边界秩与几何应用 |
| 张量分解 | Kolda & Bader, *Tensor Decompositions and Applications* | 计算方法与记号比较（不把数值分解等同于精确秩） |
| 张量渐近谱 | Strassen, *The asymptotic spectrum of tensors* (1988) | 第一卷核心理论；[DOI](https://doi.org/10.1515/crll.1988.384.102) |
| 渐近谱泛函 | *Universal points in the asymptotic spectrum of tensors* | 支撑泛函与渐近谱的对偶观点 |
| 代数复杂性 | Bürgisser–Clausen–Shokrollahi, *Algebraic Complexity Theory* | 双线性映射、张量秩与复杂度 |
| 几何复杂性 | Landsberg, *Geometry and Complexity Theory* | 张量几何在复杂性中的应用 |
| 凸几何 | Schneider, *Convex Bodies* | 平均宽度、凸体几何 |
| 凸优化 | Boyd & Vandenberghe, *Convex Optimization* | 最优化与对偶 |
| 度量几何 | Burago–Burago–Ivanov, *A Course in Metric Geometry* | 测地空间、CAT(0) 等几何概念 |
| 多样性度量 | *Diversities and the Geometry of Hypergraphs* | 多样性、信息成本与张量几何（待核具体用途） |
| 信息论 | Cover & Thomas, *Elements of Information Theory* | 熵、信息成本 |
| 抽象代数 | Dummit & Foote, *Abstract Algebra* | 环、域、模 |
| 代数数论 | Neukirch, *Algebraic Number Theory* | 数域、局部域、乘积公式 |
| $p$-adic 数 | Gouvêa, *p-adic Numbers: An Introduction* | 超度量、$p$-adic 绝对值 |
| 局部域 | Serre, *Local Fields* | 局部域与赋值 |
| 阿代尔理论 | Weil, *Basic Number Theory* | 阿代尔环与全局观点 |
| 代数几何 | Vakil, *The Rising Sea* | 代数几何背景（按需） |
| Hodge 理论 | Voisin, *Hodge Theory and Complex Algebraic Geometry* | 周期、Hodge 滤过 |
| 算术高度 | Bombieri & Gubler, *Heights in Diophantine Geometry* | 算术高度 |
| 丢番图几何 | Hindry & Silverman, *Diophantine Geometry* | 丢番图几何背景 |
| 超越数论 | Baker, *Transcendental Number Theory* | Schanuel、超越性背景 |
| 周期理论 | Kontsevich & Zagier, *Periods* | 周期与代数关系 |
| 解析数论 | Iwaniec & Kowalski, *Analytic Number Theory* | ζ 函数、素数计数 |
| 形式化数学 | *Mathematics in Lean*；[Mathlib4](https://github.com/leanprover-community/mathlib4) | Lean 4 与 Mathlib |

> 经典文献的版本、章节与页码必须在正文引用时核对；未核对前只作为预备书目。

## 四、版本核对状态

### 已登记，仍需在写作时逐条核对

- OpenAI 各预印本的提交哈希、定理编号、假设与 Lean 覆盖范围；
- 英文导论 PDF 的许可、版本更新与页码变动；
- 社区修订站点的许可与具体修改条目；
- 日英交互教材的代码许可与可复用范围；
- 经典教材的版本、卷次、页码。

### 当前确定的访问异常

| 链接 | 异常 | 记录日期 |
| --- | --- | --- |
| GCL Mathematics Programme | HTTP 404 | 2026-12-16 |

所有异常在修复前都保留在 `sources/README.md` 的“访问日志”中；不要为了让链接“看起来完整”而替换成未经确认的地址。

## 五、如何引用

1. 教材正文中的定义/定理优先引用原始论文与官方 Lean 文档；
2. 教学顺序和直觉可引用英文导论或日英交互教材，并标明是二手来源；
3. 社区修订只作为审查记录，不替代原论文；
4. 每条引用至少包含：作者/机构、标题、年份/日期、版本或 commit、定理/页码、URL、访问日期。
