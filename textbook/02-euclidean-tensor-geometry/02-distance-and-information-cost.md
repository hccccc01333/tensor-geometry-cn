---
title: "第 2 章 几何距离与信息成本"
volume: 2
chapter: 2
status: draft
sources:
  - "*Arithmetic Tensor Geometry Done Right*"
  - "OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors*"
verifiedAgainst: []
---

# 第 2 章 几何距离与信息成本

## 01 数学直觉

在张量网络中，一条共享一个 q 值标签的边承载 log₂q 比特信息；如果这条边连接两个站点，它的几何价格应等于两点的欧氏距离乘以 log₂q。把第三个站点加入同一共享标签时，新价格增量就是“绕路”的几何成本。

## 02 可视化理解

把一条二进制线放在平面上，移动线的一个端点会线性改变价格；把一个站点放在线段上不增加成本，抬离线段后成本按半周长增加。对 q 值标签，整个图形在价格轴上按 log₂q 缩放。

## 03 严格数学定义

记 $\delta(I)=H(D_I(2))$ 为站点集 $I$ 共享一个二进制标签的价格；一般 $q$ 值标签价格按 $H(D_I(q))=\delta(I)\log_2 q$ 延拓。定义**站点距离** $d(x,y)=\delta(\{x,y\})$。价格系统满足局部单调、直和可加、张量积可乘，并且 $\delta(\{x\})=0$。给定三个站点，额外成本（绕路增益）为
$$
 g(C)=\Delta(ABC)-|AB|=\frac{|AC|+|CB|-|AB|}{2}.
$$

## 04 逐步数学推导

**三站点下界（割计数）**：记三边长度 $a=|BC|,b=|CA|,c=|AB|$。设三条边 $AB,BC,CA$ 上的线容量分别为 $x,y,z$（以比特计），它们能局部产生三站点共享 $q$ 值标签。隔离站点 $A$ 的割秩要求 $x+z\ge\log_2q$，同理 $x+y\ge\log_2q$、$y+z\ge\log_2q$。把这三式分别乘以
$$
 \frac{b+c-a}{2},\qquad \frac{c+a-b}{2},\qquad \frac{a+b-c}{2},
$$
相加后左边正好是 $cx+ay+bz$（即网络的总价格），右边是 $\frac{a+b+c}{2}\log_2q=\Delta(ABC)\log_2q$。因此任何电线网络的总价格至少为 $\Delta(ABC)\log_2q$。这个割计数下界与兼容测量的精确值一致，但**并不能**说明每条边都能取等；等号可达性是更强的构造问题。

## 05 可执行实验

**教学实验（规划中）**：用纯 Python 计算给定三点半周长与绕路增益；固定 $A,B$ 并把 $C$ 沿椭圆移动，验证 $g(C)$ 恒定。该实验将作为“共享指标三角形”交互组件的数学核心。

## 06 形式化证明

待补。距离与二进制标签的定价属于 ETG 主定理；Family 379 的 Lean 文档覆盖了相应论文，但本仓库未逐条核对形式化定理。

## 07 例题与习题

1. 三点 $A=(0,0),B=(4,0),C=(0,3)$，共享一个 4 值标签，按 $\Delta$ 计价是多少？
2. 若把 $C$ 移到 $AB$ 的中点，绕路增益是多少？

::: details 参考提示
1. 边长 $5,3,4$，$\Delta=6$；$4$ 值标签 $\log_2 4=2$，价格 $12$。
2. $C$ 在线段 $AB$ 上，$\Delta=|AB|=4$，绕路增益 $4-4=0$。
:::

## 08 原始论文对照

| 教材内容 | 来源 | 位置 / 编号 | 状态 |
| --- | --- | --- | --- |
| 距离、共享标签价格、割计数下界 | *Arithmetic Tensor Geometry Done Right* | Ch. 0, 4, 6；Ch. 0 pp. 7–13 | 已核（PDF 2026-12-15；为教材推导） |
| mean width 定价与分享 | OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors* | 摘要/引言；定理编号待核 | 论文声明 |
