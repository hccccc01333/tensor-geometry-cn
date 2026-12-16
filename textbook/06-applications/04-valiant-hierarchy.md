---
title: "第 4 章 Valiant 复杂性层级"
volume: 6
chapter: 4
status: draft
sources:
  - "OpenAI, *Paths, trees and grids separate Valiant's hierarchy*（2026-11-24）"
  - "OpenAI math；OAI Math Revised"
verifiedAgainst: []
---

# 第 4 章 Valiant 复杂性层级

## 01 数学直觉

Valiant 的 VP/VNP 对应“多项式大小的算术电路”与“可指数求和的定义”；P vs NP 的代数类似物是 VP≠VNP。论文声称证明 VP≠VNP，并沿树/路径/网格三种图给出电路、ABP、公式之间的分离。

## 02 可视化理解

网格图上的“状态和”是一项指数大的求和，但可由 VNP 生成；如果它可由小型算术电路计算，就得到过短的计算。张量几何下界通过测试“每列条目是否互异”把这变成矛盾。

## 03 严格数学定义

**VP**：由多项式大小算术电路计算的代数多项式族。**VNP**：多项式大小的指数和，其中项由多项式时间可计算的关系索引。**图状态和**：在给定图上对所有满足局部约束的配置加权求和定义的多项式。

## 04 逐步数学推导

**论文声称**（摘要）：$VP\ne VNP$ 在任意域上成立；见证是 $n\times n$ 网格上的状态和，属于 VNP，且需要 $n^{\Omega((\log n)^{1/12})}$ 大小的算术电路。在同一构造下，二叉树、路径上的状态和分别分离了算术电路 vs 代数分支程序（ABP）、ABP vs 公式；所有这些下界在 degree-component border complexity 中成立。论文还刻画了各模型下状态和具有多项式大小的图族。

## 05 可执行实验

**教学实验（规划中）**：枚举小网格上的状态和，展示其指数项数与多项式电路规模；使用高维张量网络记号检查模型差异。

## 06 形式化证明

Family 379 的 Lean 文档列出本文；实际完整性/假设范围待查官方文档。

## 07 例题与习题

1. 用一句话解释为什么对 $2^n$ 项求和本身不意味着不能在 VP 中。
2. 论文的三个图族（路径、树、网格）分别对应哪类计算模型的分离？

::: details 参考提示
1. 求和可以重排/因式分解（如 $\prod (x_i+y_i)$），所以指数多定义项可能仍有小电路；VNP 与 VP 的区别在于是否有多项式大小电路。
2. 路径：公式 vs ABP/或 ABP 分支；树：电路 vs ABP；网格：VP vs VNP。具体对应以摘要/原文为准。
:::

## 08 原始论文对照

| 教材内容 | 来源 | 位置 / 编号 | 状态 |
| --- | --- | --- | --- |
| VP≠VNP、图状态和、三个模型下界 | OpenAI, *Paths, trees and grids separate Valiant's hierarchy*（2026-11-24） | 摘要；21 页 | 论文声明 |
| 社区讨论与后续 | OpenAI math；OAI Math Revised | 待核 | 论文声明/待核 |
