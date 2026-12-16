---
title: "第 6 章 Schanuel 猜想"
volume: 6
chapter: 6
status: draft
sources:
  - "OpenAI, *Schanuel's conjecture*（2026-12-09）"
  - "Family 382"
verifiedAgainst: []
---

# 第 6 章 Schanuel 猜想

## 01 数学直觉

Schanuel 猜想预测：若复数的 m 个指数 $z_1,\dots,z_m$ 在 Q 上线性无关，则 $z_i$ 与 $e^{z_i}$ 这 2m 个数中至少有 m 个代数无关。它解释了为何 e、π 等超越数之间不应有“意外的”代数关系。OpenAI 2026-12-09 的论文声称证明了这一猜想。

## 02 可视化理解

把 z 看成路径上对 du/u 的积分，$e^z$ 是终点；周期估计给路径积分与代数关系之间的定量张力。m 个独立方向给 m 个必须独立的超越方向。

## 03 严格数学定义

**代数无关**：一组数的每个非零有理系数多项式都不为零。**Schanuel 猜想**：对 $z=(z_1,\dots,z_m)\in\mathbb C^m$，
$$
 \operatorname{trdeg}_{\mathbb Q}\mathbb Q(z_1,\dots,z_m,e^{z_1},\dots,e^{z_m})\ge\operatorname{rk}_{\mathbb Q}(z).
$$
**四指数猜想**是 m=2 的特殊情形；论文还证明强版本。

## 04 逐步数学推导

**论文声称**（摘要、Theorem 1.1）：证明 Schanuel 猜想；进而 $e,\pi,\log\pi,e^\pi,\pi^e$ 联合代数无关。证明把 z 当作从 1 到 $e^z$ 的路径上 du/u 的积分，并对周期使用算术估计。还证明四指数猜想及其强形式，并由 Macintyre–Wilkie 定理推出实指数域的一阶理论可判定。这里是研究声明；具体定理编号、版本与 Lean 覆盖需回原论文与官方文档核对。

## 05 可执行实验

**教学实验（规划中）**：用数值近似观察若干指数/对数关系（例如 $e^{\log 2}=2$）只是数值相等；说明数值无法证明代数无关。

## 06 形式化证明

Family 382 Lean 文档列出本文；具体覆盖了 Schanuel、四指数等哪些陈述需按 `lean/docs/382.md` 核对，本仓库不将其当作已验证。

## 07 例题与习题

1. Schanuel 猜想对 $z_1=\log2,z_2=\log3$ 给出什么结论？
2. 为什么 Lindemann–Weierstrass 定理不能推出 Schanuel 猜想？

::: details 参考提示
1. 若 $\log2,\log3$ 在 Q 上线性无关，则四个数中至少两个代数无关；更具体可推出 $e,\pi$ 等的无关性结论需细查。
2. Lindemann–Weierstrass 只适用于代数数指数，且处理的是指数的线性无关；Schanuel 对所有复指数（包括可能代数独立方向）给出计数，是更强的猜想。
:::

## 08 原始论文对照

| 教材内容 | 来源 | 位置 / 编号 | 状态 |
| --- | --- | --- | --- |
| Schanuel、四指数、强形式、可判定性推论 | OpenAI, *Schanuel's conjecture*（2026-12-09） | 摘要、Theorem 1.1；21 页 | 论文声明 |
| Lean 范围 | Family 382 | 待核 | 待核 |
