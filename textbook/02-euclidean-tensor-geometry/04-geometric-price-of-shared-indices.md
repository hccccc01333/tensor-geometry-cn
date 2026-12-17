---
title: "第 4 章 共享指标的几何价格"
volume: 2
chapter: 4
status: draft
sources:
  - "*Arithmetic Tensor Geometry Done Right*"
  - "OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors*"
  - "原书 Ch. 6, p. 41；[EG] Proposition 5.2 等"
verifiedAgainst: []
---

# 第 4 章 共享指标的几何价格

## 01 数学直觉

一个 q 值共享标签在站点集 I 上的几何价格应是 $\Delta(I)\log_2q$：指数部分来自信息量 log₂q，几何部分来自站点凸包的半周长。多个独立共享标签同时出现时，价格按乘积结构相加。

## 02 可视化理解

三条边分别放着 q 个取值电线的三角形，标签越“多值”，每条边的价格越高；把三个站点拉成一个瘦长三角形，半周长变小，价格随之下降。

## 03 严格数学定义

对独立共享标签乘积 $Y=\bigotimes_\nu D_{I_\nu}(q_\nu)$，定义
$$
 w(Y)=\sum_\nu \Delta(I_\nu)\log_2 q_\nu.
$$
ETG 定价定理（论文声明，原书 Ch. 6）表明，对每个兼容价格 H 都有 $H(Y)=w(Y)$；一般张量 $T$ 则满足 $H(T)=\Delta(S)\log_2\phi_S(T)$，其中 $\phi_S$ 是谱点。

## 04 逐步数学推导

**信息复制/子模性**：设标签在集合 A 上可读，并想把它复制到新站点。ETG 的复制不等式（原书 Theorem 6.3，论文声明）为
$$
 H(T^+)-H(T)\le [\delta(A\cup B)-\delta(A)]\log_2q.
$$
例如取 $A=\{A\}$ 为单个站点、$B=\{B,C\}$ 为另外两个站点，并取 $T$ 为只在 $A$ 上有定义的 $q$ 值标签（向量 $D_{\{A\}}(q)$，价格 $H(T)=0$）。由复制不等式，把标签复制到 $B,C$ 后价格至多增加
$$
 H(D_{ABC}(q))-H(D_{\{A\}}(q))
 \le[\delta(ABC)-\delta(A)]\log_2q
 =\Delta(ABC)\log_2q.
$$
结合定价定理，这正好给出三站点共享标签的价格 $\Delta(ABC)\log_2q$。因此共享标签的价格由整个站点集的半周长控制，而不是三条边电线价格之和。

**为什么三角形价格是半周长**（原书 Ch. 6, pp. 41–42；这里只列证明路线）：
- **上界**：Behrend（1946）给出集合 $B\subseteq\{1,\dots,\lfloor n/3\rfloor\}$，$|B|=n^{1-o(1)}$，且 $B$ 不含非平凡三项等差数列。在三条大小为 $n$ 的电线上，分别在 $B,C,A$ 处用局部投影器保留 $j-i\in B$、$k-j\in B$、$k-i=2u$（$u\in B$）。因为 $(j-i)+(k-j)=k-i=2u$，无等差数列性迫使 $j-i=k-j=u$，所以
  $$
  D_{ABC}\bigl(\lfloor n/3\rfloor|B|\bigr)\preceq D_{AB}(n)\otimes D_{BC}(n)\otimes D_{CA}(n).
  $$
  对 $H$ 取对数、除以 $\log n$ 并令 $n\to\infty$，得 $2\delta(T)\le|AB|+|BC|+|CA|$。
- **下界**：由复制不等式推出 $\delta$ 的子模性，从而添加线段 $[0,v]$ 恰好增加 $|v|$（原书 pp. 41–42 的 Minkowski 和论证）。让 $T$ 与反射 $-T$ 的 Minkowski 和 $T+(-T)$ 等于三条边向量段之和，得到
  $$
  2\delta(T)=\delta(T)+\delta(-T)\ge\delta(T+(-T))=|e_1|+|e_2|+|e_3|.
  $$
  结合上界即得 $\delta(T)=\frac12(|e_1|+|e_2|+|e_3|)=\Delta(T)$。

## 05 可执行实验

**教学实验（规划中）**：实现一个表格，输入三角形的三条边和标签大小 q，输出 ${w}$ 与割计数下界，并比较直接连接三条边与只用两条边树的成本。

## 06 形式化证明

待补。$\delta(I)=\Delta(I)$ 与复制不等式对应 ETG 的几何主定理；具体 Lean 覆盖范围见 Family 379，待逐条核对。

## 07 例题与习题

1. 单位等边三角形上共享一个 4 值标签，其价格是多少？
2. 若把一个二进制标签从站点 A 复制给 B,C，A,B,C 为单位等边三角形，价格增加的允许上界是多少？

::: details 参考提示
1. $\Delta\log_2 4=(3/2)\cdot2=3$。
2. 由复制不等式，$[\delta(ABC)-\delta(A)]\log_2 2=(3/2-0)\cdot1=3/2$。
:::

## 08 原始论文对照

| 教材内容 | 来源 | 位置 / 编号 | 状态 |
| --- | --- | --- | --- |
| 独立共享标签的价格、复制、子模性 | *Arithmetic Tensor Geometry Done Right* | Ch. 6, pp. 38–45（定理 6.3 等） | 已核（PDF 2026-12-15；作为教材引用） |
| 共享指标成本与半周长 | OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors* | 摘要、引言、定价部分 | 论文声明 |
| Behrend 构造与三角形 3/2 上界 | 原书 Ch. 6, p. 41；[EG] Proposition 5.2 等 | 编号待核 | 论文声明/待核 |
