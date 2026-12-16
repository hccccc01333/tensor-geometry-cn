---
title: "第 3 章 凸包与平均宽度"
volume: 2
chapter: 3
status: draft
sources:
  - "*Arithmetic Tensor Geometry Done Right*"
  - "Schneider, *Convex Bodies*"
verifiedAgainst: []
---

# 第 3 章 凸包与平均宽度

## 01 数学直觉

取一个方向，把点集投影到一条直线上，投影的长度就是“影子”的宽度；在所有方向上平均这个宽度，再除以 2，就得到平均宽度。对多边形，这个平均宽度正好是周长的一半，因此几何信息被压缩成了一个可积分的周长。

## 02 可视化理解

旋转光线方向，三角形在直线上的影子先变长再变短；影子长度对方向的平均只依赖各边长度。一个线段在所有方向上的平均影子长度是 $2/\pi$ 倍它的长度，除以 2 后正好还原线段长度。

## 03 严格数学定义

对非空有限集 $I\subset\mathbb R^2$，方向宽度 $b_I(\theta)=\max_{x\in I}x\cdot u_\theta-\min_{x\in I}x\cdot u_\theta$，归一化平均宽度 $\Delta(I)=\frac12\int_0^\pi b_I(\theta)\,d\theta$。因线性投影只依赖凸组合，$I$ 可换成其凸包 $\operatorname{conv}I$。

## 04 逐步数学推导

**影子公式**（原书 Ch. 4; 经典 Cauchy 周长公式）：若 $\operatorname{conv}I$ 是非退化多边形，则
$$
 \Delta(I)=\frac12\operatorname{perimeter}(\operatorname{conv}I).
$$
证明骨架：固定一般方向，沿凸包边界走一圈，投影坐标从最低点单调升到最高点，再降回，因此每点的影子被走过两次，$2b_I(\theta)=\sum_j|v_j\cdot u_\theta|$。对 $\theta\in[0,\pi]$ 积分，每条边 $v_j$ 的贡献是 $2|v_j|$，总共 $2$ 倍周长，再除以 $4$ 得半周长。退化情形（全部共线）由连续性或直接积分得到。

## 05 可执行实验

**教学实验（规划中）**：用 Python 采样方向 $\theta$，对给定点集计算投影宽度并做数值积分，与凸包半周长对比；也可用 `matplotlib` 动画（后续可选依赖）展示旋转阴影。

## 06 形式化证明

待补。平均宽度的严格形式化可作为 Lean 几何项目的入门练习，但当前 `lean/` 未覆盖此内容。

## 07 例题与习题

1. 求线段 $[0,L]$ 的 $\Delta$；求等边三角形边长 $1$ 的 $\Delta$。
2. 为什么把点移到凸包内部不改变 $\Delta$？若新增的点在凸包外呢？

::: details 参考提示
1. 线段 $\Delta=L$；等边三角形半周长 $3/2$。
2. 投影的最值在凸包顶点取得，故凸包不变则 $\Delta$ 不变；凸包外点可能增大凸包，从而增大 $\Delta$。
:::

## 08 原始论文对照

| 教材内容 | 来源 | 位置 / 编号 | 状态 |
| --- | --- | --- | --- |
| 平均宽度、影子公式、半周长 | *Arithmetic Tensor Geometry Done Right* | Ch. 4, pp. 28–32 | 已核（PDF 2026-12-15） |
| 凸几何背景（Brunn–Minkowski 等） | Schneider, *Convex Bodies* | 待核 | 待核 |
