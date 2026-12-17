---
title: "第 6 章 张量的阿代尔比较"
volume: 4
chapter: 6
status: draft
sources:
  - "OpenAI, *Adelic comparison for tensors and Hodge filtrations*"
  - "*Arithmetic Tensor Geometry Done Right*"
verifiedAgainst: []
---

# 第 6 章 张量的阿代尔比较

## 01 数学直觉

ATG 的域迹方法只比较复嵌入与单个素数处的整除；阿代尔比较把所有素数处的大小与全局几何测量放进同一个加权不等式。代价出现在每个局部损失里，而预算是全局高度。

## 02 可视化理解

把同一个张量放在所有位置：∞ 处看 Frobenius 范数，每个素数 p 处看最大 p-adic 绝对值。局部测量可以比全局小，但“下降的总加权量”受 λ 倍高度的限制。

## 03 严格数学定义

原书 Ch. 13（pp. 79–80）对 AC 主定理的转述：取全虚数域（totally imaginary，没有实嵌入；必要时可添入 $i$ 做到）$K$，对每个 $\lambda>0$，存在局部测量的概率分布 $P_v$ 与同一个全局测量 $H$，使对所有非零张量 $T$：
$$
 P_v(T)\le H(T)+λ\log F_v(T),\qquad
 \sum_v n_v\bigl(\mathbb E P_v(T)-H(T)\bigr)\ge0,
$$
同一个 $H$ 对所有 $T$ 和所有 $\lambda>0$ 通用；$H$ 与 $P_v$ 对张量积可加，且对非零标量 $c\in K^\times$ 有 $H(c)=0$、$P_v(c)=\lambda\log|c|_v$（见 `[AC]` Theorem A.1）。定义局部间隙
$$
 g_v=H(T)+\lambda\log F_v(T)-P_v(T)\ge0,
$$
则期望间隙的加权和满足 $\sum_v n_v\mathbb E g_v\le\lambda h(T)$。

## 04 逐步数学推导

**矩阵原型**：对秩 q 的整数矩阵 T，Smith 标准形 $UTV=\operatorname{diag}(d_1,\dots,d_q,0)$，D=∏d_j 是最大公因子。利用 AM–GM 和乘积公式，
$$
 \sum_p \log\Bigl(\frac1q\sum_{j=1}^q|d_j|_p^\lambda\Bigr)\le \lambda\log\|T\|_F.
$$
当 λ→∞ 时每个素数 p 处的项趋于 rank_{F_p}(T) 的 log。这个 Smith 标准形证明只适用于矩阵，但它揭示了一般张量阿代尔比较的结构：把“素数处秩下降的深度”换成加权的局部测量，全局项由高度控制。

## 05 可执行实验

**教学实验（规划中）**：对整数矩阵 diag(1,p^m) 计算局部 p-adic 项、对多个 p 求和并与 λ log‖T‖_F 比较；验证 m 增大时局部间隙趋于 1 bit。

## 06 形式化证明

待补。AC 主定理形式化范围见 Family 382；当前仓库未核对具体 Lean 声明。

## 07 例题与习题

1. 对 T=diag(1,2^m)，p=2, λ=1，计算 F∞(T)、2-adic 局部项与高度。
2. 为什么不能把每个位置的局部测量简单相加当作全局测量？

::: details 参考提示
1. $F∞=\sqrt{1+2^{2m}}$，高度为 $\log_2F∞$；局部项趋于 $\log_2(1+2^{-m})$ 等，可由原书 p. 80 公式核对。
2. 同一局部测量在不同位置（尤其有限与无限位置）对“大小”敏感不同：系数可能在 2-adic 小而 3-adic 大；需要全局 H 与加权分布。
:::

## 08 原始论文对照

| 教材内容 | 来源 | 位置 / 编号 | 状态 |
| --- | --- | --- | --- |
| 阿代尔比较主要结论 | OpenAI, *Adelic comparison for tensors and Hodge filtrations* | 摘要与引言已核；Theorem A.1 经原书 Ch. 13 p. 79 转述（原文编号待核） | 论文声明（摘要/引言已核） |
| 矩阵 Smith 标准形原型与高度预算 | *Arithmetic Tensor Geometry Done Right* | Ch. 13, pp. 78–80 | 已核（PDF 2026-12-15） |
