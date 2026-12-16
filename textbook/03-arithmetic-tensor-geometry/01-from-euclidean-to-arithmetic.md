---
title: "第 1 章 从欧氏几何到算术几何"
volume: 3
chapter: 1
status: draft
sources:
  - "*Arithmetic Tensor Geometry Done Right*"
  - "OpenAI, *Arithmetic tensor geometry*（2026-12-11）"
verifiedAgainst: []
---

# 第 1 章 从欧氏几何到算术几何

## 01 数学直觉

欧氏张量几何假设张量是精确的。但数论中的张量常来自两个共轭嵌入：在一个嵌入下它很像昂贵目标，在另一个嵌入下它又很像便宜候选。这里同时出现“数值很小”和“被 2 的高次幂整除”两类误差；算术张量几何研究几何价格如何穿过它们。

## 02 可视化理解

在整数格 2^{-b}Z 中，Z 有 b 位二进制小数；G 位于 2^qZ 的粗格上；L 很小。I_2 的三块拼图（Z 秩 1，G 在下三角，L 在上三角）显示：只盯小数部分或只盯整除都会误判。

## 03 严格数学定义

**双误差分解**（原书 Ch. 8）：对目标 Y，写成
$$
 Y=Z+G+L,\quad Z_i\in2^{-b}\mathbb Z,\quad G_i\in2^q\mathbb Z,\quad \|L\|_F\le\varepsilon\|Y\|_F,
$$
其中 b≥0,q≥1 为整数，ε≥0，i 遍历所有条目。Z 是候选逼近，G 是整除误差，L 是范数误差。

## 04 逐步数学推导

**秩一作弊矩阵**：取 M=2^q，$Z_{ij}=M^{i-j}$（1≤i,j≤r）。Z 秩为 1；下三角元素是 M 的倍数，上三角元素很小。于是 $I_r=Z+G+L$ 中 G 取下三角的负值、L 取上三角的负值。但右上角 $M^{-(r-1)}$ 需要 $b=q(r-1)$ 位二进制分母，使 $b/(b+q)\to1-1/r$：当 r 大时，算术刚性定理的假设失效。这正是双误差定理必须控制分母占比的原因。

## 05 可执行实验

**教学实验（规划中）**：对 r=2,3,4 和 q=2,4 构造上述秩一 Z，验证 $I_r=Z+G+L$、G 可被 $2^q$ 整除，并计算 Z 的最小 b 与相对 Frobenius 误差。现有 `tensor_basics.rank_over_q` 可用于精确秩验证。

## 06 形式化证明

Family 382 的 Lean 文档列出 ATG 及相关论文，但本仓库未核对具体形式化覆盖；本章只引用论文与英文导论的陈述。

## 07 例题与习题

1. 对 r=2，验证 Z 的秩 1、b=q，并写出 G,L。
2. 为什么 G 的条目可以很大而 L 的条目很小？这如何解释定理条件 θ>0？

::: details 参考提示
1. $Z=\begin{pmatrix}1&M^{-1}\\M&1\end{pmatrix}$，$G=\begin{pmatrix}0&0\\-M&0\end{pmatrix}$，$L=\begin{pmatrix}0&-M^{-1}\\0&0\end{pmatrix}$。
2. 两个误差来自不同位置；θ=1−α−β 中 β=b/(b+q) 度量分母占比，只有 β 远离 1 时几何下界才占主导。
:::

## 08 原始论文对照

| 教材内容 | 来源 | 位置 / 编号 | 状态 |
| --- | --- | --- | --- |
| 双误差分解、秩一作弊矩阵 | *Arithmetic Tensor Geometry Done Right* | Ch. 8, pp. 50–54 | 已核（PDF 2026-12-15） |
| 算术张量几何主问题 | OpenAI, *Arithmetic tensor geometry*（2026-12-11） | 摘要与引言 | 论文声明 |
