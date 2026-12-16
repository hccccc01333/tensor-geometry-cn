---
title: "第 1 章 从张量渐近谱到几何空间"
volume: 2
chapter: 1
status: draft
sources:
  - "OpenAI, Euclidean geometry in the asymptotic spectrum of tensors (2026-11-24)"
  - "Arithmetic Tensor Geometry Done Right, Ch. 4–6"
verifiedAgainst: []
---

# 第 1 章 从张量渐近谱到几何空间

## 01 数学直觉

前五章把张量看成抽象资源；这一章给每个指标一个欧氏空间中的位置，并追问：能否给所有位置的张量同时定价，使一条共享二进制标签的电线成本恰好等于两端距离？答案来自 Strassen 渐近谱与欧氏几何的结合：在每个站点集合上取谱点，并用平均宽度重新标定。

## 02 可视化理解

把两个站点放在直线两端，共享标签画成连接它们的线段，成本是线段长度；第三个站点加入后，三站点共享标签的成本是凸包的平均宽度，三角形情形即半周长。改变第三点的位置，成本随之连续变化。

## 03 严格数学定义

设站点集 $S\subset\mathbb R^2$ 有限且 $|S|\ge2$，$D_S(q)=\sum_{j=1}^q\bigotimes_{x\in S}e_j$。**归一化平均宽度**为
$$
 \Delta(S)=\frac12\int_0^\pi b_S(\theta)\,d\theta,\qquad
 b_S(\theta)=\max_{x\in S}x\cdot u_\theta-\min_{x\in S}x\cdot u_\theta,
$$
其中 $u_\theta=(\cos\theta,\sin\theta)$。在 ETG 论文中，一个**价格** $H$ 是 $\log_2\phi$ 的正倍数，其中 $\phi$ 是每个站点集合 $S$ 上的谱点（局部映射单调、直和可加、张量积可乘）；论文要求这些谱点对所有平面位置兼容，并满足距离归一化与凸性。

## 04 逐步数学推导

**一致性检查**：一条二进制线段的成本规定为它的长度 $1$。若把第三个站点加成等边三角形，则按共用的平均宽度公式应取 $\Delta(S)=3/2$，而兼容性要求 $H(D_S(2))=\Delta(S)\log_2\phi_S(D_S(2))$。于是同一个线张量在新站点集合中必须满足 $\log_2\phi_S(\text{wire})=2/3$，即 $\phi_S(\text{wire})=2^{2/3}$。这解释了为什么不能只用一个固定的割秩：站点集合变了，归一化尺度也要变。

## 05 可执行实验

**教学实验（规划中）**：给定若干平面点，数值计算各方向投影宽度并用梯形法估计 $\Delta(S)$，再与凸包半周长比较。交互版计划允许拖动顶点（`SharedIndexTriangleLab`，在第二卷 第 3–4 章共用）。

## 06 形式化证明

OpenAI Family 379 的 Lean 文档（`lean/docs/379.md`）覆盖 ETG 及其应用论文；本仓库未独立复核其形式化范围。本章只引用论文中“兼容价格存在”的陈述，不声称已有 Lean 验证。

## 07 例题与习题

1. 证明：把第三个站点放在线段的延长线上还是线段上，会得到不同的 $\Delta$；计算两种情形的成本。
2. 边长为 $3,4,5$ 的三角形，其 $\Delta$ 是多少？若三站点共享一个 8 值标签，按 $\Delta\log_2 q$ 计价应是多少？

::: details 参考提示
1. 在线段上时三点凸包退化为线段，$\Delta$ 等于线段长；在延长线上凸包是更大的线段，长度增加。
2. $\Delta=(3+4+5)/2=6$；$q=8$ 时成本为 $6\log_2 8=18$。
:::

## 08 原始论文对照

| 教材内容 | 来源 | 位置 / 编号 | 状态 |
| --- | --- | --- | --- |
| 价格、兼容平面测量与平均宽度 | OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors*（2026-11-24） | 摘要与引言；具体定理号待核 | 论文声明 |
| 共享标签、平面放置与半周长 | *Arithmetic Tensor Geometry Done Right* | Ch. 1–7 | 已核（PDF 2026-12-15） |
| 渐近谱公理 | Strassen (1988) | 待核 | 待核 |
