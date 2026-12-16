---
title: "第 4 章 张量限制与退化"
volume: 1
chapter: 4
status: draft
sources:
  - "Arithmetic Tensor Geometry Done Right, Ch. 1–2, 5"
  - "Strassen (1988), The asymptotic spectrum of tensors"
verifiedAgainst: []
---

# 第 4 章 张量限制与退化

## 01 数学直觉

“限制”回答的是：能否在每个站点各自做线性变换，把张量 $Y$ 变成 $X$？它是在资源 $Y$ 上做局部操作，不能在不同站点之间搬运指标。它比“$X$ 是 $Y$ 的线性组合”严格得多，也是张量复杂度与算术几何共同的偏序来源。

“退化”则允许我们让一个依赖参数 $t$ 的局部变换在 $t\to0$ 时变得不可逆，从而在极限中得到更简单的张量。第 3 章的 $W$ 就是 $F(t)/t$ 的退化，因此边界秩可以严格小于精确秩。

## 02 可视化理解

把张量画成多站点网络：限制 $X\preceq Y$ 是在每个站点前接一个“局部线性黑箱”$A_i$；退化 $X\triangleleft Y$ 则是一族黑箱 $A_i(t)$，$t\ne0$ 时都可逆，$t=0$ 时可能把某些方向压扁成零。可以把退化想象成：张量网格在参数路径上滑动，最后“压”到边界上。

## 03 严格数学定义

**定义 4.1（局部映射与限制）**。设 $X,Y\in V_1\otimes\cdots\otimes V_s$。若存在各站点线性映射 $A_i:V_i\to V_i$ 使

$$
 X=(A_1\otimes\cdots\otimes A_s)Y,
$$

则称 $X$ 是 $Y$ 的**限制**，记作 $X\preceq Y$。若所有 $A_i$ 可逆，则称 $X,Y$ **等价**（在同一局部轨道上）。

**定义 4.2（退化）**。若存在参数族 $A_i(t)$，对 $t\ne0$ 可逆，且

$$
 X=\lim_{t\to0}(A_1(t)\otimes\cdots\otimes A_s(t))Y,
$$

则称 $X$ 是 $Y$ 的一个**退化**，记作 $X\triangleleft Y$。

这个定义在应用时常借助多项式族；不同文献对底域与闭包约定略有差异（见原书对退化的用法）。

## 04 逐步数学推导

**命题 4.1（单调性）**。若 $X\preceq Y$，则

$$
 \operatorname{rank}X\le\operatorname{rank}Y,\qquad
 \operatorname{\underline{rank}}X\le\operatorname{\underline{rank}}Y,\qquad
 \operatorname{rank}X_A\le\operatorname{rank}Y_A
$$

对每个割 $A$ 成立。若 $X\triangleleft Y$，则 $\operatorname{\underline{rank}}X\le\operatorname{\underline{rank}}Y$。

**证明。** 每个简单张量经 $A_1\otimes\cdots\otimes A_s$ 后仍是简单张量（可能为零），故秩不增。对展平矩阵，局部映射合并为左右两个矩阵，矩阵乘积不增秩。边界秩的单调性由定义与极限的闭性得到；退化情形直接取极限即可。$\square$

**例 4.1（边界秩的退化解释）**。第 3 章中 $W$ 的边界秩为 2，是因为 $W=\lim_{t\to0}F(t)/t$，而 $F(t)/t$ 的秩至多 2。若没有局部映射的限制，“边界秩”会变成没有内容的闭包概念；正是乘积群轨道使退化有结构。

**与渐近限制的关系。** 第 5 章将允许 $n$ 份 $Y$ 的副本做局部变换，并只允许 $2^{o(n)}$ 个分支：这正是 Strassen 的渐近限制 $X\lesssim Y$。精确限制是“一份副本”的初等情形，而渐近谱的势在于把 $n\to\infty$ 的平均行为变成可乘可加的谱点。

## 05 可执行实验

**教学实验（规划中）**：用 Python 的精确有理数高斯消元检查若干小张量的展平秩在随机局部映射下的变化及其矩阵秩；进一步枚举/符号检验 $W$ 的切片空间是否由两个秩 1 矩阵张成。实验目的是观察“限制只能降低秩”，不能替代单调性证明。现有代码基础为 `experiments/python/tensor_basics.py` 的 `rank_over_q`。

## 06 形式化证明

**状态：待补（Lean 4）。** 形式化命题 4.1 需要 Mathlib 的向量空间张量积与矩阵秩工具；当前 `lean/` 目录只包含第 1 章的最小共享标签定义。本章不声称已有 Lean 验证。

## 07 例题与习题

1. 证明 $X\preceq Y$ 且 $Y\preceq Z$ 蕴含 $X\preceq Z$；并举一个退化不是限制的例子。
2. 设 $X\triangleleft Y$，证明 $X$ 的所有展平秩不超过 $Y$ 的对应展平秩。
3. 解释为什么 $F(t)/t\to W$ 给出 $W\triangleleft F(t)/t$，进而得到边界秩 2。

::: details 参考提示
1. 逐站点复合线性映射；退化不是限制参见第 3 章的 $W$。
2. 写出展平矩阵的极限，并利用秩的闭性。
3. 对张量整体做标量放缩 $t^{-1}$，它可写成局部映射 $(t^{-1}\mathrm{id})^{\otimes3}$；当 $t\to0$ 时该映射不可逆，而 $t^{-1}F(t)=W+O(t)\to W$，所以 $W$ 是 $F(t)$ 的退化极限。
:::

## 08 原始论文对照

| 教材内容 | 来源 | 位置 / 编号 | 核对状态 |
| --- | --- | --- | --- |
| 局部映射、限制与张量幂 | *Arithmetic Tensor Geometry Done Right* | Ch. 1, pp. 14–17；Ch. 5, pp. 33–37 | 已核（PDF 2026-12-15） |
| 退化、边界秩与轨道闭包 | Strassen (1988)；Landsberg | 待核 | 待核 |
| 渐近限制 $\lesssim$ 与谱点 | 原书 Ch. 5；Strassen | 待核 | 论文声明/经典结果 |

> [!WARNING] 研究状态
> 本章只给出限制与退化的初等定义与一般性质，不涉及 OpenAI 预印本中的任何具体新定理。
