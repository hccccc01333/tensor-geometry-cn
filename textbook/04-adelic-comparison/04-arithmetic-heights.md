---
title: "第 4 章 算术高度"
volume: 4
chapter: 4
status: draft
sources:
  - "*Arithmetic Tensor Geometry Done Right*"
  - "Bombieri & Gubler, *Heights in Diophantine Geometry*"
  - "OpenAI, *Adelic comparison…*"
verifiedAgainst: []
---

# 第 4 章 算术高度

## 01 数学直觉

高度把一个整体对象（有理数、射影点或张量）在所有位置的大小压缩成一个数：越大表示算术复杂度越高。乘积公式保证高度在缩放/坐标变换下受控，因此它是阿代尔不等式中自然的“全局预算”。

## 02 可视化理解

把每个位置的对数大小看成一条柱子；对有理数用通常高度 $h(x)=\sum_v\log^+|x|_v$，所有非正贡献被截掉，正贡献之和就是高度。对张量则加权求和局部范数。

## 03 严格数学定义

对数 $h(x)=\sum_v \log^+|x|_v$（数域上乘权重 n_v，且 ∑n_v log^+ 等），其中 $\log^+t=\max(0,\log t)$。原书采用的张量高度为
$$
 h(T)=\sum_v n_v\log F_v(T),\quad F_\infty(T)=\|T\|_F,\quad F_p(T)=\max_i|T_i|_p
$$
（有理张量、有限位置）；归一化后它是齐次的：$h(cT)=h(T)$。

## 04 逐步数学推导

**计算例子**：T=(3/5,4/5)。F∞=1，F_5=5（因为 |3/5|_5=5、|4/5|_5=5），其它素因子处 F_p=1，故 h(T)=log₂5。等价地，清分母得到 (3,4)，F∞=5、所有 F_p=1，高度也是 log₂5。对 (1/2,1/3,5/6)，清分母化为 (3,2,5)，高度为 $\log_2\|(3,2,5)\|$。原书 Ch. 13 p. 77 有这些例子。向量高度与射影高度不同，使用时应说明定义（如 $\log\max$ 或 Frobenius 范数）。

## 05 可执行实验

**教学实验（规划中）**：用 Python Fraction 对有理张量清分母、除 gcd，验证高度不随有理标量缩放变化；对 diag(1,p^m) 计算局部间隙。

## 06 形式化证明

待补；高度在 Mathlib/数论库可能已有，需单独核对。

## 07 例题与习题

1. 计算 T=(1/2,1/3,5/6) 的高度。
2. 验证 h(2T)=h(T)。

::: details 参考提示
1. 清分母为 (3,2,5)，Frobenius 范数 $\sqrt{38}$，高度 $\log_2\sqrt{38}$（原书 p. 77 即 $\frac12\log_2 38$）。
2. 按乘积公式对每个位置缩放 c=2 的贡献相加为 0，因此高度不变。
:::

## 08 原始论文对照

| 教材内容 | 来源 | 位置 / 编号 | 状态 |
| --- | --- | --- | --- |
| 高度定义、清分母计算、例子 | *Arithmetic Tensor Geometry Done Right* | Ch. 13, pp. 77–80 | 已核（PDF 2026-12-15） |
| 一般高度理论 | Bombieri & Gubler, *Heights in Diophantine Geometry* | 待核 | 待核 |
| AC 论文中的高度 | OpenAI, *Adelic comparison…* | 摘要；定义位置待核 | 论文声明 |
