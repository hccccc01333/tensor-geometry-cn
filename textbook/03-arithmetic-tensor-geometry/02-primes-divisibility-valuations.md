---
title: "第 2 章 素数、整除性与赋值"
volume: 3
chapter: 2
status: draft
sources:
  - "*Arithmetic Tensor Geometry Done Right*"
  - "Gouvêa, *p-adic Numbers: An Introduction*；Neukirch"
verifiedAgainst: []
---

# 第 2 章 素数、整除性与赋值

## 01 数学直觉

在整数里，“可被 p^q 整除”和“通常绝对值小”是两种不同的接近零的方式。赋值 v_p 记录整除深度，p-adic 绝对值把深度转成数值大小；两者与通常绝对值一起构成所有“位置”。

## 02 可视化理解

在数轴上，普通绝对值看 0 附近；p-adic 绝对值则形成一棵树：越能被 p 整除的数越靠近根。例如在 2-adic 度量下，2,4,8 越来越小，而 1/2 反而在“变远”。

## 03 严格数学定义

对素数 p 和非零有理数 x，令 $v_p(x)$ 为 p 在分子中的指数减分母中的指数，定义 $|x|_p=p^{-v_p(x)}$，$|0|_p=0$；通常绝对值记 $|x|_\infty$。称 v_p 为 p-进赋值。

## 04 逐步数学推导

**基本性质**：(1) $|xy|_p=|x|_p|y|_p$；(2) **超度量三角不等式** $|x+y|_p\le\max(|x|_p,|y|_p)$，因为 $v_p(x+y)\ge\min(v_p(x),v_p(y))$。若 $|x|_p\ne|y|_p$，则等号成立。**例**：8 与 1/8 在 2-adic 下分别为 1/8 与 8；1+2+4+... 的有限和在 2-adic 下接近 −1。

## 05 可执行实验

**教学实验（规划中）**：给定有理数 x 和若干素数 p，用 `fractions.Fraction` 计算 v_p 与 |x|_p；验证超度量不等式并比较实绝对值。

## 06 形式化证明

待补。v_p 与绝对值在 Mathlib 中已有基础，但本仓库未形式化本章。

## 07 例题与习题

1. 计算 $|40|_\infty, |40|_2, |40|_5, |40|_3$，并验证乘积公式的有限项。
2. 若 $|x|_2>|y|_2$，证明 $|x+y|_2=|x|_2$。

::: details 参考提示
1. $40,1/8,1/5,1$；$\log 40-3-\log5=0$（以 2 为底）。
2. 若 $|x+y|_2<|x|_2$，则 $x=(x+y)-y$ 给出 $|x|_2\le\max(|x+y|_2,|y|_2)<|x|_2$，矛盾。
:::

## 08 原始论文对照

| 教材内容 | 来源 | 位置 / 编号 | 状态 |
| --- | --- | --- | --- |
| 赋值、$p$-adic 绝对值、超度量不等式 | *Arithmetic Tensor Geometry Done Right* | Ch. 13, pp. 76–78 | 已核（PDF 2026-12-15） |
| 标准数论背景 | Gouvêa, *p-adic Numbers: An Introduction*；Neukirch | 待核 | 待核 |
