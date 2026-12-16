---
title: "第 4 章 欧氏误差与算术误差"
volume: 3
chapter: 4
status: draft
sources:
  - "*Arithmetic Tensor Geometry Done Right*"
  - "OpenAI, *Arithmetic tensor geometry*"
verifiedAgainst: []
---

# 第 4 章 欧氏误差与算术误差

## 01 数学直觉

张量的 Frobenius 范数测量“整体离目标多远”；dyadic 分母测量“候选有多复杂”；2^q 整除测量“隐藏在低精度中的误差有多大”。双误差定理需要三者同时受控。

## 02 可视化理解

把每个条目画在一条“精度线”上：2^{-b}Z 的格点间隔是 2^{-b}，2^qZ 的格点间隔是 2^q；L 是那些小到可以忽略的尾巴。

## 03 严格数学定义

Frobenius 范数 $\|T\|_F=(\sum_i|T_i|^2)^{1/2}$；$N_Y$ 是 Y 的条目数（含零）；$b,q,\varepsilon$ 如双误差分解；令
$$
 \alpha=\log_2(1+3\varepsilon),\quad \beta=\frac{b}{b+q},\quad \theta=1-\alpha-\beta.
$$
误差强度由 t=α+β 综合，θ 是“剩余几何杠杆”。

## 04 逐步数学推导

**为什么是两个误差**：如果只有 L 小，可以把 Y 直接写成 Z+L，取 Z=Y 就无所谓；但 Z 必须在 dyadic 格上。G 大时似乎可以吸收整除部分，但 Z 的小数位数 b 决定它不能无限精确。若 q 大而 b 小，则 G 很强、Z 有界，几何成本必须保留；若 b 与 q 同阶，例如作弊矩阵 b≈q(r−1)，β 接近 1，定理失效。**数值例子**：若 ε=0.001、b=1、q=99，则 α≈0.00432、β=0.01、θ≈0.9857，几何下界仍然很强。

## 05 可执行实验

**教学实验（规划中）**：计算不同 (b,q,ε) 下的 α,β,θ；绘制 θ 的等值面并观察 b/q→1 时 θ→−1。

## 06 形式化证明

待补。相关定量定理在 ATG 论文与英文导论 Ch. 9；Family 382 Lean 范围待核对。

## 07 例题与习题

1. 取 ε=0.01，求使 θ>0 的 β 上界。
2. 为什么 b 增长会让 Z 的条码更细，却反而削弱几何结论？

::: details 参考提示
1. α=log₂1.03≈0.0426，故 β<0.9574。
2. b 越大，Z 允许的复杂度越高，可用很多二进制小数“伪装”出昂贵目标；β=b/(b+q) 增大，θ 减小。
:::

## 08 原始论文对照

| 教材内容 | 来源 | 位置 / 编号 | 状态 |
| --- | --- | --- | --- |
| Frobenius 误差、dyadic 分母、误差参数 | *Arithmetic Tensor Geometry Done Right* | Ch. 8–9, pp. 50–59 | 已核（PDF 2026-12-15） |
| 算术误差框架 | OpenAI, *Arithmetic tensor geometry* | 摘要/引言 | 论文声明 |
