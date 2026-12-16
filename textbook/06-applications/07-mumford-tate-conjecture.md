---
title: "第 7 章 Mumford–Tate 猜想"
volume: 6
chapter: 7
status: draft
sources:
  - "OpenAI, *The Mumford–Tate conjecture for abelian varieties*（2026-12-09）"
  - "Voisin；标准 Hodge 理论"
verifiedAgainst: []
---

# 第 7 章 Mumford–Tate 猜想

## 01 数学直觉

对定义在数域上的阿贝尔簇 A，Hodge 结构给出的 Mumford–Tate 群应等于每个素数 ℓ 的 Galois 像的 Zariski 闭包的单位分量。论文声称对所有数域上的阿贝尔簇、每个素数 ℓ 证明了该猜想，并用周期矩阵的超越次数刻画。

## 02 可视化理解

A 的一阶同调 W=H_1(A(C),Q)：一边是 Hodge 结构决定的群 MT(A)，另一边是 Tate 模给出的 Galois 表示 G_ℓ；猜想说两者单位分量相同。

## 03 严格数学定义

**Mumford–Tate 群** MT(A)：通过 Hodge 态射 $h:\operatorname{Res}_{\mathbb C/\mathbb R}\mathbb G_m\to\mathrm{GL}(W)$ 分解的最小 Q-代数子群。**Mumford–Tate 猜想**：对每个素数 ℓ，Galois 像的 Zariski 闭包单位分量 $G_\ell^\circ$ 与 MT(A) 的对应群相等（按论文的 connected group 表述，含权标量）。

## 04 逐步数学推导

**论文声称**（摘要、Theorem 1.1）：对任意数域 F 上的阿贝尔簇 A 与每个素数 ℓ，证明 Mumford–Tate 猜想；等价地，H_1(A) 的完整周期矩阵在代数数上的超越次数等于 MT(A) 的维数。通过特化与 Jossen 对 Abelian case 的约化，还得到 finitely generated subfields of C 上的 1-motives 的猜想。证明细节与准确群表述见原文；具体 Lean 范围待查。

## 05 可执行实验

**教学/阅读实验（规划中）**：对椭圆曲线 $y^2=x^3-x$ 计算 CM 情形下的 Hodge 群与 Galois 表示的基本形状（需先修代数几何）；这里只作为后续阅读目标。

## 06 形式化证明

待补；Family 382 文档列出该论文，具体形式化覆盖未核验。

## 07 例题与习题

1. 解释 Mumford–Tate 群与 Hodge 结构的关系。
2. 为什么“对每个素数 ℓ”比“存在一个 ℓ”更强？

::: details 参考提示
1. MT(A) 是使 Hodge 态射 $h$ 分解的最小代数群；它给出 H_1 上 Hodge 结构的代数包络。
2. 对每个 ℓ 同时成立排除了例外素数的可能；galois 像的 ℓ-adic 表示与 Hodge 结构应在所有 ℓ 处一致，单个 ℓ 可能不够。
:::

## 08 原始论文对照

| 教材内容 | 来源 | 位置 / 编号 | 状态 |
| --- | --- | --- | --- |
| Mumford–Tate 猜想与 1-motives 推广 | OpenAI, *The Mumford–Tate conjecture for abelian varieties*（2026-12-09） | 摘要、Theorem 1.1；21 页 | 论文声明 |
| 背景 | Voisin；标准 Hodge 理论 | 待核 | 待核 |
