---
title: 术语库
description: 张量几何中文教材的中英文术语、符号、简短定义与核对状态。
---

# 术语库

本页是 `glossary/terms.yaml` 的人类可读视图。术语以“中文名（English, 缩写）”出现；符号约定与后续章节统一。

> [!NOTE] 状态说明
> 状态列中，**样章已用** 表示术语已在当前的样本第 1–2 章中使用并核对；**待核** 表示该术语来自原始论文或后续卷，定义和译名仍需按原文核定。

| 中文 | English | 记号 | 简短说明 | 状态 |
| --- | --- | --- | --- | --- |
| 张量 | tensor | $T\in V_1\otimes\cdots\otimes V_s$ | 对每个站点输入分别线性的多重线性对象 | 样章已用 |
| 站点 | site | — | 张量结构中一个独立的位置，对应一个向量空间和一个指标 | 样章已用 |
| 对偶空间 | dual space | $V^*$ | 从 $V$ 到基域 $K$ 的所有线性映射（线性泛函）组成的向量空间 | 样章已用 |
| 线性泛函 | linear functional | $\alpha\in V^*$ | 接收一个向量、输出一个标量的线性映射，例如 $\alpha(x,y)=ax+by$ | 样章已用 |
| 共享指标（共享标签） | shared index / shared label | — | 同时属于若干站点的同一个指标；$D_I(d)$ 是 $I$ 共享一个 $d$ 值标签的张量 | 样章已用 |
| 张量积 | tensor product | $V\otimes W$ | 满足双线性泛性质的向量空间；指标按站点合并 | 样章已用 |
| 简单张量 / 纯张量 | simple / pure tensor | $u_1\otimes\cdots\otimes u_s$ | 可写成一个逐站点张量积的张量 | 样章已用 |
| 张量秩 | tensor rank | $\operatorname{rank}(T)$ | 写成简单张量之和所需的最少项数 | 样章已用 |
| 边界秩 | border rank | $\underline{\operatorname{rank}}(T)$ | 在极限意义下逼近 $T$ 的简单张量所需的最少项数 | 待核 |
| 张量收缩 | tensor contraction | $C_{ij}=\sum_k A_{ik}B_{kj}$ | 在对偶指标对上配对求和，得到新张量 | 样章已用 |
| 张量网络 | tensor network | — | 以张量为顶点、以被收缩指标为边的图 | 样章已用（直观） |
| 局部映射 | local map | $A\otimes B\otimes C$ | 各站点独立作用线性映射，不允许跨站点混合 | 待核（原始论文约定） |
| 限制 | restriction | $X\preceq Y$ | $X$ 可由 $Y$ 经各站点局部映射得到 | 待核 |
| 退化 | degeneration | — | 通过参数极限得到目标张量的过程 | 待核 |
| 直和 | direct sum | $U\oplus V$ | 在每个站点分块直和，交叉块为零 | 待核 |
| 渐近限制 | asymptotic restriction | $X\lesssim Y$ | 在次指数多个直和块与 $o(n)$ 比特代价下的张量幂限制 | 待核 |
| 渐近谱 | asymptotic spectrum | — | 所有谱点构成的集合 | 待核 |
| 谱点 | spectral point | $\phi$ | 满足单调、直和可加、张量积可乘等公理的张量函数 | 待核 |
| 割秩 | cut rank | $r_A(T)$ | 沿割 $A\mid A^c$ 展平后的矩阵秩 | 待核 |
| 平均宽度 | mean width | $\Delta(I)$ | 平面有限点集在方向宽度上的归一化平均；多边形情形为半周长 | 待核 |
| 半周长 | half-perimeter | $\frac12(|AB|+|BC|+|CA|)$ | 三角形情形的 $\Delta$ | 待核 |
| 共享标签 | shared label | $D_I(d)$ | 站点集 $I$ 共同持有同一个 $d$ 值标签的张量 | 待核（原书写法） |
| 双误差分解 | two-error decomposition | $Y=Z+G+L$ | 同时分离数值误差 $L$ 与整除误差 $G$ | 待核 |
| 整除误差 | divisibility error | $G\in 2^q\mathbb Z$ | 在指定二进制位上被强制整除的误差 | 待核 |
| $p$-adic 绝对值 | $p$-adic absolute value | $|x|_p$ | 由 $p$-进赋值定义的绝对值，满足超度量不等式 | 待核 |
| 乘积公式 | product formula | $\log|x|_\infty+\sum_p\log|x|_p=0$ | 所有位置对数绝对值之和为零 | 待核 |
| 算术高度 | arithmetic height | $h(T)$ | 各位置局部范数对数的加权和 | 待核 |
| 阿代尔比较 | adelic comparison | — | 把所有位置的局部损失与全局高度联系起来的比较定理 | 待核 |
| 同时阿代尔比较 | simultaneous adelic comparison | SAC | 多重局部约束下的阿代尔比较推广 | 待核 |
| 绝对谱高度 | absolute spectral height | — | SAC 与 projective line 上的谱高度对象 | 待核 |
| 切片秩 | slice rank | $\operatorname{sr}(T)$ | 写成“一个站点向量 × 其余站点矩阵”的切片之和的最少项数 | 待核 |

## 命名约定

- 中英文首次出现时写成“中文（English, 可选缩写）”；
- 原始论文中的符号若与教材已有符号冲突，以原论文为准并在本表登记；
- 没有官方中译的术语优先保留英文并给出解释，不强行造词；
- 发现误译或定义偏差，请用内容 Issue 模板报告。
