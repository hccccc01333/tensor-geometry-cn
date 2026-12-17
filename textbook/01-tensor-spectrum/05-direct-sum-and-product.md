---
title: "第 5 章 张量的直和与直积"
volume: 1
chapter: 5
status: draft
sources:
  - "Arithmetic Tensor Geometry Done Right, Ch. 1, 4–5"
  - "Strassen (1988)"
verifiedAgainst: []
---

# 第 5 章 张量的直和与直积

## 01 数学直觉

对张量有两种容易混淆的“合并”方式。**直和**是“在几个备选方案中选一个”：把每个站点的空间分块，交叉块置零。**张量积**是“两个实验同时独立进行”：在每个站点把两组指标合并成有序对。

矩阵秩对直和是精确可加的；但一般张量的精确秩对直和不总是可加。Strassen 曾提出著名的**直和猜想**（$s\ge3$ 时 $\operatorname{rank}(U\oplus V)=\operatorname{rank}(U)+\operatorname{rank}(V)$），2019 年 Shitov 给出了反例（*Counterexamples to Strassen's direct sum conjecture*, Acta Mathematica）。正因如此，第 7 章的谱点不是从精确张量秩“顺便”继承直和可加性，而是把直和可加列为公理之一。

## 02 可视化理解

把 $U\oplus V$ 画成一层层互不相交的块：在每个站点选择“第一块”或“第二块”，只有全选第一块或全选第二块的部分非零，混选块全零。把 $U\otimes V$ 画成站点指标维数的乘积，每一份独立数据都保留，像把两张表按站点合并成“记录对”。

## 03 严格数学定义

设 $U,V$ 定义在同一站点集 $S=\{1,\dots,s\}$ 上，$U\in\bigotimes_i A_i$，$V\in\bigotimes_i B_i$。

**直和** $U\oplus V\in\bigotimes_i(A_i\oplus B_i)$ 定义如下：把 $U$ 放在所有站点都取 $A_i$ 的块，把 $V$ 放在所有站点都取 $B_i$ 的块，其余混合块为零；多个张量的直和 $\bigoplus_j T_j$ 同理。

**张量积** $U\otimes V$ 定义在两个同站点空间的张量积上；在基下对应 Kronecker 积，坐标是

$$
 (U\otimes V)_{(i_1,k_1)\cdots(i_s,k_s)}
 =U_{i_1\cdots i_s}V_{k_1\cdots k_s}.
$$

$T^{\otimes n}$ 表示 $n$ 个独立副本，不共享指标。

## 04 逐步数学推导

**命题 5.1（割秩与直和/张量积）**。对任意割 $A$：

$$
 r_A(U\oplus V)=r_A(U)+r_A(V),\qquad
 r_A(U\otimes V)=r_A(U)\,r_A(V).
$$

**证明。** 沿割展平时，直和变成块对角矩阵，两块不交叉，秩相加；“全在块内”的标签不贡献跨割秩，与跨割标签公式一致。张量积的展平矩阵是 Kronecker 积，秩相乘，取对数后 $\log r_A$ 相加。$\square$

**推论**：$\log r_A$ 在直和上不是相加的（$\log(a+b)\ne\log a+\log b$），而在张量积上相加；这正解释了第 4 章的积分 $J$ 在直和上会上升、在张量积上却相加的现象。

关于普通张量秩，只能无条件地陈述以下简单事实：

- $\operatorname{rank}(U\otimes V)\le \operatorname{rank}(U)\operatorname{rank}(V)$（展开两个分解）；
- $\operatorname{rank}(U+V)\le \operatorname{rank}(U)+\operatorname{rank}(V)$；
- 对**矩阵**（二阶张量），$\operatorname{rank}(U\oplus V)=\operatorname{rank}(U)+\operatorname{rank}(V)$。

一般 $s\ge3$ 时，直和的可加性并非无条件的初等结论；把这一点当作“显然”会误导后续阅读。

**谱点的处理。** 第 7 章定义谱点 $\phi$ 时规定 $\phi(U\oplus V)=\phi(U)+\phi(V)$、$\phi(U\otimes V)=\phi(U)\phi(V)$。于是 $H=a\log\phi$ 在直和上取下式：

$$
 H(U\oplus V)=a\log\bigl(2^{H(U)/a}+2^{H(V)/a}\bigr),
$$

它介于 $\max\{H(U),H(V)\}$ 与 $\max\{H(U),H(V)\}+a\log2$ 之间。这就是第 0 章“求和只多付对数溢出”的代数来源。

## 05 可执行实验

**教学实验（规划中）**：用 `rank_over_q` 验证两个矩阵的对角块直和秩等于秩之和；再用三阶张量的显式展平矩阵验证命题 5.1 的割秩公式。对一般三阶张量，可随机生成小整数张量并枚举低秩分解，观察精确秩在直和下的行为；注意 Shitov 的反例表明可加性一般会失效，不要把有限枚举结果当作可加性的证明。

## 06 形式化证明

**状态：待补。** 在 Lean 中需先形式化有限直和、张量积与展平。已有最小示例只覆盖第 1 章的共享标签；本章的命题 5.1 与第 7 章的谱点公理是合适的后续形式化目标。

## 07 例题与习题

1. 设站点为 $A,B,C$，$U$ 是连接 $A,B$ 的 $d$ 维线（在 $C$ 处取平凡因子），$V$ 是连接 $B,C$ 的 $d$ 维线（在 $A$ 处取平凡因子）。分别计算 $U\oplus V$ 与 $U\otimes V$ 在隔离三个站点时的割秩，并与 $\log r_A(U)$ 比较。
2. 证明 $\operatorname{rank}(U\otimes V)\le\operatorname{rank}(U)\operatorname{rank}(V)$。
3. 举例说明 $\log$ 割秩在直和下不可加；这给第 4 章的 $J$ 造成什么问题？

::: details 参考提示
1. 在跨 $U$ 与 $V$ 的割上分别为 $d+1$（直和，$d$ 加 1）和 $d^2$（张量积，乘），取对数。
2. 把 $U,V$ 的最优简单张量分解逐项相乘并展开。
3. 两个单位线的直和，$\log(1+1)=1$ 而 $\log1+\log1=0$；$J$ 对直和溢出增长，需要换用对直和可加的谱点。
:::

## 08 原始论文对照

| 教材内容 | 来源 | 位置 / 编号 | 核对状态 |
| --- | --- | --- | --- |
| 直和、张量积、$T^{\otimes n}$ 与谱点的四条 | *Arithmetic Tensor Geometry Done Right* | Ch. 1, pp. 16–17；Ch. 4–5 | 已核（PDF 2026-12-15） |
| 张量秩的直和猜想与反例 | Shitov (2019), *Counterexamples to Strassen's direct sum conjecture*, Acta Mathematica；Strassen 原始猜想 | 论文已通过 Crossref 核对标题/作者/期刊/年份；原猜想出处待补 | 已核（反例文献）；原猜想待核 |
| 直和可加/张量积可乘的公理化 | Strassen, *The asymptotic spectrum of tensors* | 待核 | 论文声明 |

> [!WARNING] 研究状态
> 不要把本章的“谱点对直和可加”误读为“任意张量的精确秩对直和可加”。后者被 Shitov (2019) 的反例否定；第 7 章会正式定义谱点并说明它为何是合适的替代。
