---
title: "第 3 章 p-adic 数与超度量"
volume: 3
chapter: 3
status: draft
sources:
  - "*Arithmetic Tensor Geometry Done Right*"
  - "Gouvêa；Serre, *Local Fields*"
verifiedAgainst: []
---

# 第 3 章 p-adic 数与超度量

## 01 数学直觉

有理数在通常绝对值下完备化得到实数；在 p-adic 绝对值下完备化得到 Q_p。Q_p 中的级数收敛规则与实数相反：项越来越被 p 整除才趋于零。超度量使“三角形”变成等腰三角形，也让局部域成为阿代尔理论的积木。

## 02 可视化理解

实数轴上的区间像“套娃”一样相交；p-adic 球则是要么不相交、要么包含的树状结构。一个球中的任意点都是中心。

## 03 严格数学定义

Q_p 是 Q 关于 $|\cdot|_p$ 的完备化，是一个完备的超度量域；其元素可写成形式 Laurent 级数 $\sum_{n\ge-N}a_np^n$，$a_n\in\{0,\dots,p-1\}$。赋值与绝对值连续延拓，整数环为 $\mathbb Z_p=\{|x|_p\le1\}$。

## 04 逐步数学推导

**收敛例子**：$s_n=1+5+\cdots+5^{n-1}=(5^n-1)/4$ 在通常意义下发散，但在 5-adic 下
$$
 |s_n-(-1/4)|_5=|5^n/4|_5=5^{-n}\to0.
$$
所以 1+5+5²+...= −1/4 在 Q_5 中成立。这里每一项的 5-adic 绝对值指数级衰减，而实绝对值增长。**超度量等号**：球 $B(x,r)=\{y:|x-y|_p\le r\}$ 中任一点都是中心；两球相交必有一个包含另一个。

## 05 可执行实验

**教学实验（规划中）**：用有理数近似 π_5 等的 p-adic 展开，或验证上面级数的收敛；用 Python 实现 p-adic 赋值并计算截断误差。

## 06 形式化证明

待补；Mathlib 有 p-adic 数的基础建设，但本仓库未覆盖。

## 07 例题与习题

1. 在 Q_2 中，2^n 与 2^{-n} 哪个更接近 0？
2. 证明 p-adic 球中任一点都是球心。

::: details 参考提示
1. $|2^n|_2=2^{-n}\to0$；$2^{-n}$ 的绝对值为 $2^n$，不接近 0。
2. 若 $y\in B(x,r)$ 且 $z\in B(x,r)$，则 $|z-y|_p\le\max(|z-x|_p,|x-y|_p)\le r$，故 $B(x,r)\subseteq B(y,r)$；反向同理。
:::

## 08 原始论文对照

| 教材内容 | 来源 | 位置 / 编号 | 状态 |
| --- | --- | --- | --- |
| $p$-adic 数、完备化、$p$-adic 收敛 | *Arithmetic Tensor Geometry Done Right* | Ch. 13, pp. 77–78 | 已核（PDF 2026-12-15） |
| 标准参考 | Gouvêa；Serre, *Local Fields* | 待核 | 待核 |
