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
取 A 为单个站点、B 为另外两点、T=D_A(2) 时，$\delta(A)=0$，于是把三站点共享标签“额外接入”的价格上界是 $\delta(A\cup B)\log_2q=\Delta(ABC)\log_2q$。这解释了为什么几何价格不是各边电线价格之和：共享标签通过一个顶点上的局部等同测试就可以分发。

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
