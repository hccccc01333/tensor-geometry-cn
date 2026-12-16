---
title: "第 5 章 核心定理及证明"
volume: 5
chapter: 5
status: draft
sources:
  - "OpenAI, *Simultaneous adelic comparison and arithmetic tensor geometry*"
  - "OpenAI, *Absolute spectral height inequalities on the projective line*"
  - "OpenAI, *Adelic comparison for tensors and Hodge filtrations*"
verifiedAgainst: []
---

# 第 5 章 核心定理及证明

## 01 数学直觉

SAC 的核心结论是：一个几何泛函与每个素数一个概率律可以同时服务所有代数整数张量和所有正尺度，且总期望损失受尺度乘以无穷高度控制。证明的关键是把 AC 的逐尺度构造统一化，并在有限环极限中处理频率区间。

## 02 可视化理解

统一性金字塔：底层是有限环上的离散测量；中层用尺度 λ 连接不同精度；顶层得到对所有 T 通用的 H 与 μ_p。顶层结论直接进入 Beal/强力数应用。

## 03 严格数学定义

论文中的主结论（按摘要）：带代数整数条目的非零张量、平面指标；存在一个几何泛函 $H$ 与每个素数 p 的概率律 $\mu_p$，对所有张量 T 与所有尺度 λ>0，局部测量 $P_p$ 满足上界且总期望损失
$$
 \sum_p \mathbb E_{\mu_p}[\text{loss}_p(T)]\le \lambda\cdot(\text{archimedean height}).
$$
此外，在有限环极限中频率区间上的测量使多项式成本只依赖最小重标赋值。

## 04 逐步数学推导

**证明路线（论文声明；仅据摘要/引言整理）**：
1. **代数化**：把张量条目限制为代数整数，使所有局部坐标同时有定义；
2. **局部测量**：对每个素数/频率区间构造受限的谱测量；在有限环极限中验证多项式成本的“最小重标赋值”公式；
3. **统一选择**：利用对素数/尺度的联合控制，把 AC 中依赖 λ 的局部概率律换成对所有 T、λ 通用的概率律（家族层面）；
4. **全局预算**：用无穷位置的 Frobenius 范数/高度控制期望损失总和；
5. **应用**：把同时比较用于 Beal、Erdős–Mollin–Walsh 等（见第六卷 Ch.10–12）。
具体引理、定理号与精确量词必须以 SAC 原文为准；本页只给路线图。

## 05 可执行实验

**教学实验（规划中）**：用小规模矩阵的 Smith 标准形模拟 AC → SAC 的统一性；在有限素数集合上检查“同一概率律服务多个 λ”与逐 λ 优化的差别。

## 06 形式化证明

待补；Family 385 文档列出 SAC 与绝对谱高度论文，需逐条核对 Lean 形式化覆盖。

## 07 例题与习题

1. 为什么 SAC 特别要求张量条目为代数整数？
2. 有限环极限中“频率区间”的测量为何是必要的技术步骤？

::: details 参考提示
1. 使局部范数/在每个素数处约化以及全局高度同时有定义；也保证有限环极限/频率区间构造可以用上。
2. 局部测量需要在有限精度/有限环上实现并取极限；频率区间提供了 arithmetically meaningful 的局部测试位置，使多项式成本公式成立（见摘要）。
:::

## 08 原始论文对照

| 教材内容 | 来源 | 位置 / 编号 | 状态 |
| --- | --- | --- | --- |
| SAC 主结论（摘要层面） | OpenAI, *Simultaneous adelic comparison and arithmetic tensor geometry* | 摘要/引言；定理编号待核 | 论文声明 |
| 高度/统一性 | OpenAI, *Absolute spectral height inequalities on the projective line* | 待核 | 论文声明 |
| AC 基础 | OpenAI, *Adelic comparison for tensors and Hodge filtrations* | Part A | 论文声明 |
