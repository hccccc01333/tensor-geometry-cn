---
title: "第 8 章 谱泛函与渐近复杂度"
volume: 1
chapter: 8
status: draft
sources:
  - "Strassen (1988)"
  - "Bürgisser–Clausen–Shokrollahi, Algebraic Complexity Theory"
  - "Arithmetic Tensor Geometry Done Right, Ch. 5"
verifiedAgainst: []
---

# 第 8 章 谱泛函与渐近复杂度

## 01 数学直觉

矩阵乘法的“指数”$\omega$ 衡量：算两个 $n\times n$ 矩阵需要大约多少标量乘法。Strassen 算法说明朴素 $n^3$ 不是终点；研究 $\omega$ 的一类核心工具，是把矩阵乘法写成一个三阶张量 $M_n$（三个指标分别对应输出的行、列和求和的 $k$），再研究 $M_n$ 的秩、边界秩与它们的渐近行为。

谱点给张量赋一个乘性、直和可加的价格。把价格取对数，就得到可加的“复杂度测量”$H$；由此得到所有谱点中最大的那种下界，并把它和渐近秩联系起来。

## 02 可视化理解

$M_n$ 的网络有四个“输入腿”（$A$ 的 $i,k$ 与 $B$ 的 $k,j$）和两个输出腿 $(i,j)$；收缩 $k$ 就得到 $C_{ij}$。Strassen 的 7 乘法算法是 $M_2$ 张量的一种具体受限分解，把 $2\times2$ 矩阵乘法从 8 次降到 7 次；重复使用（递归）即得到指数上的改进。变换到张量后，算法的“乘法次数”就是该张量的秩/边界秩。

## 03 严格数学定义

**定义 8.1（矩阵乘法张量）**。取 $V=\mathbb C^{n\times n}$，把矩阵乘法看成双线性映射 $m_n:V\times V\to V$，$(A,B)\mapsto AB$。它在自然基下的结构张量记为 $M_n$，坐标满足

$$
 (M_n)_{(i,k),(k,j),(i,j)}=1.
$$

也就是 $M_n=\sum_{i,j,k=1}^n e_{ik}\otimes e_{kj}\otimes e_{ij}$（第三个因子取与输出坐标配对的对偶基；这里只关心秩，基的写法不影响结论）。控制 $M_n$ 的秩上界（对 $n$ 的增长阶）就给出 $\omega$ 的上界：若对无限多 $n$ 有 $R(M_n)\le n^\tau$，则 $\omega\le\tau$。

**定义 8.2（渐近秩，按精确秩）**。对非零张量 $T$，定义

$$
 \underline R(T)=\inf_{m\ge1}\operatorname{rank}(T^{\otimes m})^{1/m}
 =\lim_{m\to\infty}\operatorname{rank}(T^{\otimes m})^{1/m},
$$

其中极限存在是因为序列 $a_m=\log\operatorname{rank}(T^{\otimes m})$ 次可加（秩的次可乘性）。若文献使用边界秩代替精确秩，会得到相应的渐近边界秩；使用时应说明约定。

**定义 8.3（谱泛函）**。对谱点 $\phi$，函数 $H(T)=a\log_2\phi(T)$（$a>0$）称为相应谱泛函；它满足

$$
 H(T_1\otimes T_2)=H(T_1)+H(T_2),\quad
 H(T_1\oplus T_2)=a\log_2(2^{H(T_1)/a}+2^{H(T_2)/a}).
$$

## 04 逐步数学推导

**命题 8.1**。对任意谱点 $\phi$，有 $\phi(T)\le\underline R(T)$。若 $H(T)=a\log_2\phi(T)$，则对每个 $m$ 有

$$
 H(T)\le \frac{a}{m}\log_2\operatorname{rank}(T^{\otimes m}),
$$

因此 $H(T)\le a\log_2\underline R(T)$。

**证明。** 由命题 7.1，$\phi(T^{\otimes m})\le\operatorname{rank}(T^{\otimes m})$；由乘性，$\phi(T)^m\le\operatorname{rank}(T^{\otimes m})$；取 $m$ 次根并令 $m$ 变化取下确界。$\square$

**推论**：$\sup_\phi\phi(T)\le\underline R(T)$。Strassen 渐近谱对一般张量是否总取到这个上确界，是渐近谱理论的核心问题；本教材不把它当作初等事实。对几何张量，第二卷会引入的几何谱泛函，正是用“站点位置”构造一族有用谱点。

**例子：$n=2$ 的矩阵乘法**。$M_2$ 的秩至少为 7（下界）且 Strassen 分解给出至多 7，故精确秩为 7；朴素算法 8 次乘法并非最优。关键的是，$M_2$ 的渐近行为控制所有递归算法，而为一般上界/下界证明的谱点/几何工具提供了统一的代数框架。

## 05 可执行实验

**教学实验（规划中）**：枚举 $2\times2$ 矩阵的七个 Strassen 乘积，用 Python 标准库验证恒等式并统计乘法/加法次数；把 $M_2$ 展平为张量并观察其秩下界（展平秩不如精确秩强，需配合更细的论证）。实验只演示算法，不证明 $\omega$ 的最优性。

## 06 形式化证明

**状态：待补。** 本章涉及张量秩、渐近极限与矩阵乘法复杂度的形式化，超出当前最小 Lean 文件范围。OpenAI Family 379 的 Lean 文档确实覆盖了若干复杂度上界论文，但这些是论文中的具体形式化，不等同于本章全部定义与渐近极限的形式化。

## 07 例题与习题

1. 证明数乘与直和公理推出 $D_S(r)$ 的谱值为 $r$；由此验证张量秩 $r$ 给出 $\phi(T)\le r$。
2. 设 $T$ 的秩为 $r$，证明 $\underline R(T)\le r$。
3. 解释为什么仅从 $\operatorname{rank}(M_2)=7$ 不能直接推出 $\omega=\log_2 7$；需要什么额外的渐近信息？

::: details 参考提示
1. 直和相加；$D_S(r)=r\cdot\mathbf 1$。
2. 由 $\operatorname{rank}(T^{\otimes m})\le r^m$。
3. 需要知道 $M_n$ 对增长 $n$ 的秩/边界秩上界与下界，而不仅是一个固定小张量的精确秩；递归组合也会产生额外常数与结构限制。
:::

## 08 原始论文对照

| 教材内容 | 来源 | 位置 / 编号 | 核对状态 |
| --- | --- | --- | --- |
| 谱点、渐近限制、插值 | *Arithmetic Tensor Geometry Done Right*, Ch. 5 | pp. 33–37 | 已核（PDF 2026-12-15） |
| 矩阵乘法张量、Strassen 算法、$\omega$ | Bürgisser–Clausen–Shokrollahi；Strassen (1988) | 待核 | 待核 |
| 复杂度上界与 Lean 范围 | OpenAI Family 379（矩阵乘法等） | 待核 | 论文声明 |

> [!WARNING] 研究状态
> 本章只梳理标准代数复杂度的概念框架；具体的复杂性上界、Lean 范围与预印本结果见第六卷对应章节，引用前需核对最新版本。
