---
title: "第 4 章 绝对谱高度"
volume: 5
chapter: 4
status: draft
sources:
  - "OpenAI, *Absolute spectral height inequalities on the projective line*（2026-12-14）"
  - "Bombieri & Gubler, *Heights in Diophantine Geometry*"
verifiedAgainst: []
---

# 第 4 章 绝对谱高度

## 01 数学直觉

经典的 p-adic 逼近问一个数能多接近 0；absolute spectral height 论文问的是：在多个有限位置同时，代数点能多接近有理目标，而且误差界不含次数因子。它以 P^1 上的绝对高度和显式二次型给出界，刻画“同时多处接近”的障碍。

## 02 可视化理解

在 P^1 上，0 与 ∞ 是两个特殊点；一个代数点 x 在每个有限位置 v 都有一个“接近程度” $c_v=|\nu_v(x)|$ 与一阶截断量 $d_v$；论文用二次型 $b_T(c_v,d_v)$ 累加来给同时接近的总限制，类似一般化的乘积公式。

## 03 严格数学定义

对 $x\in\overline{\mathbb Q}\setminus\mathbb Q$（取有限 Galois 扩张 $E/\mathbb Q$），在每个有限位置 $v\mid p$ 写 $\nu_v=-\log|\cdot|_v$（$\nu_v(p)=\log p$），权重 $n_v=[E_v:\mathbb Q_p]/[E:\mathbb Q]$。绝对高度定义为
$$
 h_2(x)=\frac{1}{2[E:\mathbb Q]}\sum_{\tau:E\hookrightarrow\mathbb C}\log\bigl(1+|\tau x|^2\bigr)
 +\sum_{v}\ n_v\max\{0,-\nu_v(x)\}.
$$
令 $t_v=x$（若 $\nu_v(x)\ge0$）或 $1/x$（否则），并用论文中的一阶截断定义
$d_v=\min\{c_v,\nu_v(\partial t_v)\}$，其中 $c_v=|\nu_v(x)|$。对 $T>1$、$d\le c$，定义
$$
 b_T(c,d)=d-\frac{\bigl(\sqrt{Td_+}-\sqrt{2c-d}\bigr)_+^2}{T-1},\qquad y_+=\max\{y,0\}.
$$
论文的 Theorem 1.1 给出（$x$ 非有理）：对 $T=2$ 有 $\sum_v n_v b_2(c_v,d_v)<2h_2(x)-0.8588$；若 $x$ 是全实数（totally real），对 $T=3$ 有 $\sum_v n_v b_3(c_v,d_v)<2h_2(x)-1.3753$。摘要还说明：先在平衡条件下证明，再对非有理点通过调整目标高度去掉该条件。

## 04 逐步数学推导

**直观**：乘积公式说一阶的 $\sum\nu_v(x)$ 被无穷位置平衡；absolute spectral height 进一步控制“同时一阶/二阶接近”的代价。若不使用绝对高度而使用依赖次数的量，界会随数域次数退化；论文的卖点之一是去掉了这种依赖（摘要）。对非有理点，论文通过调整目标高度去掉平衡条件——这属于论文声明，具体陈述与证明见原文。

## 05 可执行实验

**教学实验（规划中）**：对有理数/二次无理数计算有限位置 ν_v 与 archimedean 高度项；用双变量 (c_v,d_v) 画二次型；比较 Q 与 totally real 情形的常数。

## 06 形式化证明

待补；该论文 Lean 覆盖见 Family 385 文档，尚未逐条核对。

## 07 例题与习题

1. P^1 上接近 0 的有限位置主要有哪些？接近 ∞ 呢？
2. 为什么绝对高度 $h_2$ 要取平方形式 $\log(1+|\tau x|^2)$？

::: details 参考提示
1. 接近 0：v_p(x) 大（|x|_p 小，ν_v>0）；接近 ∞：实/复嵌入通常绝对值大或 v_p(x) 很小（ν_v<0，用 1/x 处理）。
2. 平方形式避免取平方根的绝对值/分支问题，并使无穷嵌入的贡献对复共轭嵌入有自然对称；这是标准绝对高度选择，细节见论文与 Bombieri–Gubler。
:::

## 08 原始论文对照

| 教材内容 | 来源 | 位置 / 编号 | 状态 |
| --- | --- | --- | --- |
| 绝对谱高度公式、b_T 二次型、Theorem 1.1 | OpenAI, *Absolute spectral height inequalities on the projective line*（2026-12-14） | 第 1 页（摘要、引言、Theorem 1.1）已核读；证明待核 | 已核（第 1 页）；其余待核 |
| 一般高度理论 | Bombieri & Gubler, *Heights in Diophantine Geometry* | 待核 | 待核 |
