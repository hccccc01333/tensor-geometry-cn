---
title: 教材总目录
description: 《张量几何：从入门到前沿》六卷 53 章拟定目录、编写状态与来源对照。
---

# 教材总目录

> **状态说明**：以下章名是编写大纲阶段的**拟定标题**。正式编写时会根据原始论文的定义、定理与适用条件重新核定；未完成核定的标题不会作为已成立的数学结论使用。
>
> 状态：**样章** = 已有可读初稿；**待编写** = 已建目录占位，尚无正文。

| 卷 | 教材名称 | 主线 | 章节数 | 主要来源 |
| ---: | --- | --- | ---: | --- |
| 1 | [张量与渐近谱](/01-tensor-spectrum/) | 补齐张量语言与 Strassen 渐近谱 | 8 | Strassen (1988)、经典张量教材、Family 379 |
| 2 | [欧氏张量几何](/02-euclidean-tensor-geometry/) | ETG：几何谱、共享指标与几何成本 | 9 | ETG 论文、英文导论 Ch. 1–7、交互教材 |
| 3 | [算术张量几何](/03-arithmetic-tensor-geometry/) | ATG：算术误差、整除性与算术逼近 | 9 | ATG 论文、英文导论 Ch. 8–13、数论教材 |
| 4 | [阿代尔比较](/04-adelic-comparison/) | AC：局部域、整体域与比较理论 | 8 | AC 论文、英文导论 Ch. 13、代数数论 |
| 5 | [同时阿代尔比较](/05-simultaneous-comparison/) | SAC：多重局部约束与同时比较 | 6 | SAC 论文、Absolute Spectral Height 论文、Family 385 |
| 6 | [数学应用与研究前沿](/06-applications/) | 复杂度、组合、丢番图几何、解析数论与超越数论 | 13 | Family 379–385、Lean 文档、社区审查 |

## 第一卷 · 张量与渐近谱

**教学目标**：补齐理解新理论所需的数学基础。

| 章 | 标题 | 状态 | 来源 / 备注 |
| ---: | --- | --- | --- |
| 1 | [张量是什么](/01-tensor-spectrum/01-what-is-a-tensor) | 样章 | 张量积与多线性映射；英文导论 Ch. 1 |
| 2 | [张量积与张量收缩](/01-tensor-spectrum/02-tensor-product-contraction) | 样章 | 指标收缩、运算次数与张量网络；含交互实验 |
| 3 | [张量秩与边界秩](/01-tensor-spectrum/03-rank-and-border-rank) | 待编写 | 张量秩、边界秩与通用性；Landsberg；Strassen |
| 4 | [张量限制与退化](/01-tensor-spectrum/04-restriction-and-degeneration) | 待编写 | 局部映射、限制 $\preceq$、退化；ETG 与 ATG 共用语言 |
| 5 | [张量的直和与直积](/01-tensor-spectrum/05-direct-sum-and-product) | 待编写 | 直和、张量积、次可加性；英文导论 Ch. 4–5 |
| 6 | [半环与预序结构](/01-tensor-spectrum/06-semirings-and-preorders) | 待编写 | 抽象谱理论的代数框架；Strassen 渐近谱 |
| 7 | [Strassen 渐近谱](/01-tensor-spectrum/07-strassen-asymptotic-spectrum) | 待编写 | 渐近谱、谱点与支撑泛函；Strassen (1988) |
| 8 | [谱泛函与渐近复杂度](/01-tensor-spectrum/08-spectral-functionals-and-complexity) | 待编写 | 谱泛函与渐近复杂度上界；为第二卷作准备 |

## 第二卷 · 欧氏张量几何

**教学目标**：理解几何谱、共享指标与几何成本。

| 章 | 标题 | 状态 | 来源 / 备注 |
| ---: | --- | --- | --- |
| 1 | [从张量渐近谱到几何空间](/02-euclidean-tensor-geometry/01-from-spectrum-to-geometry) | 待编写 | ETG 论文框架；英文导论 Ch. 5–6 |
| 2 | [几何距离与信息成本](/02-euclidean-tensor-geometry/02-distance-and-information-cost) | 待编写 | 测地距离、信息成本与共享标签 |
| 3 | [凸包与平均宽度](/02-euclidean-tensor-geometry/03-convex-hulls-and-mean-width) | 待编写 | 凸包、投影宽度、半周长；英文导论 Ch. 4 |
| 4 | [共享指标的几何价格](/02-euclidean-tensor-geometry/04-geometric-price-of-shared-indices) | 待编写 | 共享标签半周长；英文导论 Ch. 6 |
| 5 | [张量网络与几何结构](/02-euclidean-tensor-geometry/05-tensor-networks-and-geometry) | 待编写 | 张量网络、网络几何与图形化 |
| 6 | [几何谱泛函](/02-euclidean-tensor-geometry/06-geometric-spectral-functionals) | 待编写 | 兼容平面测量、凸性、搬运不等式 |
| 7 | [几何下界与最优化](/02-euclidean-tensor-geometry/07-lower-bounds-and-optimization) | 待编写 | 最优化、最优放置、加权下界 |
| 8 | [核心定理及证明](/02-euclidean-tensor-geometry/08-core-theorem-and-proof) | 待编写 | ETG 主定理与证明 |
| 9 | [原始论文精读](/02-euclidean-tensor-geometry/09-paper-reading) | 待编写 | ETG 论文定义、定理与证明结构 |

## 第三卷 · 算术张量几何

**教学目标**：理解算术误差、整除性与算术逼近。

| 章 | 标题 | 状态 | 来源 / 备注 |
| ---: | --- | --- | --- |
| 1 | [从欧氏几何到算术几何](/03-arithmetic-tensor-geometry/01-from-euclidean-to-arithmetic) | 待编写 | 为什么几何测量必须穿过算术误差 |
| 2 | [素数、整除性与赋值](/03-arithmetic-tensor-geometry/02-primes-divisibility-valuations) | 待编写 | 素因子、赋值、$p$-进绝对值基础 |
| 3 | [p-adic 数与超度量](/03-arithmetic-tensor-geometry/03-p-adic-numbers-ultrametric) | 待编写 | Gouvêa；超度量不等式与局部域 |
| 4 | [欧氏误差与算术误差](/03-arithmetic-tensor-geometry/04-euclidean-and-arithmetic-errors) | 待编写 | Frobenius 误差、整除误差；英文导论 Ch. 8 |
| 5 | [双重误差框架](/03-arithmetic-tensor-geometry/05-two-error-framework) | 待编写 | 双误差分解与主要定量定理 |
| 6 | [算术张量成本](/03-arithmetic-tensor-geometry/06-arithmetic-tensor-cost) | 待编写 | 带算术约束的几何成本 |
| 7 | [算术逼近](/03-arithmetic-tensor-geometry/07-arithmetic-approximation) | 待编写 | 算术逼近与模比较 |
| 8 | [核心定理及证明](/03-arithmetic-tensor-geometry/08-core-theorem-and-proof) | 待编写 | ATG 主定理、证明结构与依赖 |
| 9 | [原始论文精读](/03-arithmetic-tensor-geometry/09-paper-reading) | 待编写 | ATG 论文逐节精读 |

## 第四卷 · 阿代尔比较

**教学目标**：理解局部域、整体域与比较理论。

| 章 | 标题 | 状态 | 来源 / 备注 |
| ---: | --- | --- | --- |
| 1 | [数域与局部域](/04-adelic-comparison/01-number-fields-and-local-fields) | 待编写 | 数域、嵌入、完备化、局部域 |
| 2 | [乘积公式](/04-adelic-comparison/02-product-formula) | 待编写 | 全局与局部绝对值的关系 |
| 3 | [阿代尔的数学直觉](/04-adelic-comparison/03-adelic-intuition) | 待编写 | Adele 环与“同时看所有位置”的直觉 |
| 4 | [算术高度](/04-adelic-comparison/04-arithmetic-heights) | 待编写 | 高度、局部范数与整体约束 |
| 5 | [周期与 Hodge 滤过](/04-adelic-comparison/05-periods-and-hodge-filtrations) | 待编写 | 周期、滤过与比较对象 |
| 6 | [张量的阿代尔比较](/04-adelic-comparison/06-adelic-comparison-for-tensors) | 待编写 | Adelic comparison for tensors |
| 7 | [核心定理及证明](/04-adelic-comparison/07-core-theorem-and-proof) | 待编写 | AC 主定理与证明 |
| 8 | [原始论文精读](/04-adelic-comparison/08-paper-reading) | 待编写 | AC 论文定义、定理与附录 |

## 第五卷 · 同时阿代尔比较

**教学目标**：理解多重算术约束下的理论推广。

| 章 | 标题 | 状态 | 来源 / 备注 |
| ---: | --- | --- | --- |
| 1 | [从单一比较到同时比较](/05-simultaneous-comparison/01-from-single-to-simultaneous) | 待编写 | 为什么一个局部比较不够 |
| 2 | [多重局部约束](/05-simultaneous-comparison/02-multiple-local-constraints) | 待编写 | 同时约束的结构 |
| 3 | [同时算术逼近](/05-simultaneous-comparison/03-simultaneous-arithmetic-approximation) | 待编写 | 同时逼近定理 |
| 4 | [绝对谱高度](/05-simultaneous-comparison/04-absolute-spectral-height) | 待编写 | projective line 上的谱高度 |
| 5 | [核心定理及证明](/05-simultaneous-comparison/05-core-theorem-and-proof) | 待编写 | SAC 主定理与证明 |
| 6 | [原始论文精读](/05-simultaneous-comparison/06-paper-reading) | 待编写 | SAC 与绝对谱高度论文精读 |

## 第六卷 · 数学应用与研究前沿

**教学目标**：阅读 OpenAI 相关论文及其证明，区分论文声明、形式化范围与审查状态。

| 章 | 标题 | 状态 | 主要来源 |
| ---: | --- | --- | --- |
| 1 | [矩阵乘法复杂度](/06-applications/01-matrix-multiplication-complexity) | 待编写 | *The matrix multiplication exponent is nine fourths* (Family 379) |
| 2 | [傅里叶变换复杂度](/06-applications/02-fourier-transform-complexity) | 待编写 | *The logarithmic exponent of finite Fourier transforms* (Family 379) |
| 3 | [整数乘法复杂度](/06-applications/03-integer-multiplication-complexity) | 待编写 | *The logarithmic exponent of integer multiplication on tapes* (Family 379) |
| 4 | [Valiant 复杂性层级](/06-applications/04-valiant-hierarchy) | 待编写 | *Paths, trees and grids separate Valiant’s hierarchy* (Family 379) |
| 5 | [向日葵问题](/06-applications/05-sunflower-problem) | 待编写 | *An exponential bound for sunflowers* (Family 379) |
| 6 | [Schanuel 猜想](/06-applications/06-schanuel-conjecture) | 待编写 | Family 382 |
| 7 | [Mumford–Tate 猜想](/06-applications/07-mumford-tate-conjecture) | 待编写 | Family 382 |
| 8 | [Zeta 值的代数独立性](/06-applications/08-zeta-values-algebraic-independence) | 待编写 | Family 382 |
| 9 | [p-adic 数论猜想](/06-applications/09-p-adic-number-theory) | 待编写 | Family 382、385 |
| 10 | [abc 猜想](/06-applications/10-abc-conjecture) | 待编写 | Family 383 |
| 11 | [Beal 猜想](/06-applications/11-beal-conjecture) | 待编写 | Family 385 |
| 12 | [黎曼猜想相关研究](/06-applications/12-riemann-hypothesis) | 待编写 | Family 384 |
| 13 | [其他论文与后续理论发展](/06-applications/13-other-papers-and-frontiers) | 待编写 | 追加论文、勘误与版本更新 |

> [!NOTE]
> 第六卷许多条目对应的是**研究声明**，而不是已由本教材复核的定理。每一章都必须先核对：论文版本、定理编号、Lean 形式化覆盖范围、社区修订与撤稿/修正状态。
