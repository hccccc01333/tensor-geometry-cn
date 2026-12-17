---
title: "第 5 章 周期与 Hodge 滤过"
volume: 4
chapter: 5
status: draft
sources:
  - "OpenAI, *Adelic comparison for tensors and Hodge filtrations*"
  - "*Arithmetic Tensor Geometry Done Right*"
  - "Voisin, *Hodge Theory and Complex Algebraic Geometry*"
verifiedAgainst: []
---

# 第 5 章 周期与 Hodge 滤过

## 01 数学直觉

周期是代数微分形式沿闭链积分所得的数（如 log、π、ζ(3)）；Hodge 滤过则把上同调空间按“消失阶/权”分级。AC 论文把张量比较的机器延伸到 Hodge 滤过的比较：某些滤过的相对位置必须满足一个全局的高度约束，而不能在所有位置都任意接近。

## 02 可视化理解

把周期写成矩阵（行=微分形式，列=闭链）；换基会同时改变 Hodge 滤过。比较两个嵌入下滤过的“距离”时，阿代尔比较给一个跨所有素数的总预算。

## 03 严格数学定义

设 X 是代数簇，H^m_dR(X) 带 **Hodge 滤过** $F^\bullet$（递减滤过）。**周期**是代数形式沿拓扑闭链的配对 $\int_\gamma \omega$；这些数组装成周期矩阵。AC 论文考虑穿孔直线上 weight 0 的极化整系数变分，比较其上 Hodge 滤过在两组嵌入下的行为；具体定义与假设见论文 §H1（本页未逐条核对，标论文声明）。

## 04 逐步数学推导

**AC 的滤过结论（摘要）**：固定两组嵌入与有限个容许测试，在满足 §H1（含高度界）的假设下，可以在每个尺度各选一个嵌入，使同一对嵌入对列表中的所有测试同时工作；对每个测试，编码后的滤过在两个嵌入处的归一化平方位移沿固定非主超滤子有相同极限。这展示“同一个选择同时控制多个对象”的‘同时’思想，它将在第五卷 (SAC) 中正式展开。

## 05 可执行实验

**阅读/手算实验**：计算简单周期例子 $\int_{S^1} dz/z=2π i$ 与 $\log$ 的路径依赖；用小矩阵例子观察 Hodge 滤过在两个嵌入下的距离变化。

## 06 形式化证明

待补。Hodge 滤过、周期与 AC 论文的形式化范围需查 Family 382/AC 官方文档；本章不声称相应形式化。

## 07 例题与习题

1. 解释为什么同一个幂级数在不同路径解析延拓会相差 2πi 的整数倍。
2. 为什么 AC 需要“同一对嵌入服务所有测试”？用一个反例说明不同测试选不同嵌入不够。

::: details 参考提示
1. 闭合路径绕原点的绕数给出 2πi·n；积分是路径敏感的。
2. 两个测试分别在坐标方向需要不同嵌入时，单独每个都有误差 0，但没有同一对嵌入同时控制两个坐标（原书 Ch. 17 p. 101 的 toy table）。
:::

## 08 原始论文对照

| 教材内容 | 来源 | 位置 / 编号 | 状态 |
| --- | --- | --- | --- |
| Hodge 滤过比较的结论 | OpenAI, *Adelic comparison for tensors and Hodge filtrations* | 摘要、§H1（Comparison on two sets of embeddings）、Theorem H.1；标题已核，证明待核 | 论文声明 |
| 周期、对数与路径 | *Arithmetic Tensor Geometry Done Right* | Ch. 17, pp. 99–101 | 已核（PDF 2026-12-15；教学性解释） |
| Hodge 理论背景 | Voisin, *Hodge Theory and Complex Algebraic Geometry* | 待核 | 待核 |
