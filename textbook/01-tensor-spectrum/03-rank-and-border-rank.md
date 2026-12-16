---
title: "第 3 章 张量秩与边界秩"
volume: 1
chapter: 3
status: draft
sources:
  - "Arithmetic Tensor Geometry Done Right, Ch. 1, 5"
  - "Strassen (1988), The asymptotic spectrum of tensors"
  - "Landsberg, Tensors: Geometry and Applications"
verifiedAgainst: []
---

# 第 3 章 张量秩与边界秩

## 01 数学直觉

对矩阵，秩既可以用“非零子式的最大阶数”定义，也可以用“最少几个秩 1 矩阵之和”定义，二者一致，而且有高斯消元可算。对三个或更多指标，最后一点不再成立：张量秩的计算是困难的，而且“秩”在取极限时可能跳变。

例如，一个张量可能本身需要 3 项简单张量之和，却能写成某个参数 $t\to0$ 的、每项都是 2 项简单张量之和的极限。捕捉这个跳变的最小项数，就是**边界秩**（border rank）。在渐近谱、复杂度和退化理论里，边界秩比精确秩更自然；而我们又要时刻分清“精确”与“极限”。

本章只讨论有限维复向量空间上的张量；换域时秩可能改变，这一点对有限域或特征 $p$ 尤其重要。

## 02 可视化理解

把分解 $T=\sum_{r=1}^{R}u_r\otimes v_r\otimes w_r$ 想成"三维数组的 $R$ 层秩 1 薄片之和"。矩阵情形每层是一个外积 $uv^{\mathsf T}$，可以用秩-1 因子分解画成一条边；三阶张量的一层是三个向量的乘积，画成一张三脚桌。边界秩则是"把三脚桌挤到极限"：每一项的腿可以越来越长、方向越来越歪，但桌子的项数不增加，极限却收敛到另一个张量。

## 03 严格数学定义

设 $V_1,\dots,V_s$ 是 $\mathbb C$ 上的有限维向量空间，$T\in V_1\otimes\cdots\otimes V_s$。

**定义 3.1（张量秩）**。

$$
 \operatorname{rank}(T)=\min\Bigl\{R:\ T=\sum_{r=1}^{R}u^{(1)}_r\otimes\cdots\otimes u^{(s)}_r,\ u^{(i)}_r\in V_i\Bigr\}.
$$

**定义 3.2（边界秩）**。$\operatorname{\underline{rank}}(T)$ 是满足下列条件的最小整数 $R$：存在多项式（或解析）族 $T(t)$（$t\ne0$），使每个 $T(t)$ 的秩至多 $R$，且 $T(t)\to T$（$t\to0$）。等价地，$T$ 属于秩至多 $R$ 的张量集合的（闭包意义下的）边界。

对矩阵（$s=2$）两种秩相同；对 $s\ge3$，边界秩可以严格小于精确秩。显然总有

$$
 \operatorname{\underline{rank}}(T)\le \operatorname{rank}(T).
$$

## 04 逐步数学推导

### 命题 3.1（展平秩是两种秩的下界）

对任意把指标分成两组的展平 $T\mapsto T_A$，

$$
 \operatorname{rank} T_A\le \operatorname{\underline{rank}}(T)\le \operatorname{rank}(T).
$$

**证明。** 每个简单张量的展平矩阵秩至多为 1，所以秩至多 $R$ 的张量展平秩至多 $R$。取 $T(t)\to T$，每个 $T(t)$ 的展平矩阵秩至多 $R$；秩至多 $R$ 的矩阵集合由所有 $(R+1)\times(R+1)$ 子式为零定义，是闭集，故极限 $T$ 的展平秩也至多 $R$。这同时给出精确秩和边界秩的下界。$\square$

### 例 3.1：一个秩 3、边界秩 2 的张量

取 $a,b$ 为 $\mathbb C^2$ 的一组基，令

$$
 W=b\otimes a\otimes a+a\otimes b\otimes a+a\otimes a\otimes b.
$$

这个张量是量子信息中的三比特 $W$ 态，也是理解精确秩与边界秩差异的最小例子。

**先证边界秩至多 2。** 令

$$
 F(t)=(a+tb)^{\otimes3}-a^{\otimes3}
 =tW+t^2V+t^3b^{\otimes3}.
$$

$F(t)$ 是两个简单张量之差，因此对每个 $t$ 都有 $\operatorname{rank}F(t)\le2$。对 $t\ne0$，

$$
 \frac{F(t)}{t}=W+tV+t^2b^{\otimes3}\longrightarrow W\qquad(t\to0),
$$

且左边每个张量的秩至多 2。所以 $\operatorname{\underline{rank}}(W)\le2$。

**再证精确秩等于 3。** 把第一个指标作为行指标，按 $(a,a),(a,b),(b,a),(b,b)$ 排列后两个指标，$W$ 的展平矩阵是

$$
 W_A=\begin{pmatrix}0&1&1&0\\1&0&0&0\end{pmatrix},
$$

秩为 2。因此若 $\operatorname{rank}(W)\le2$，它必须恰好是两项简单张量之和：

$$
 W=u_1\otimes M_1+u_2\otimes M_2,\qquad u_1,u_2\ \text{线性无关},\quad \operatorname{rank}M_i=1.
$$

在以 $u_1,u_2$ 为基的第一因子上，三个切片必是 $M_1,M_2$ 的倍数，所以 $W$ 关于第一个指标的切片空间必须由两个线性无关的秩 1 矩阵张成。可是在原基下，$W$ 的两个非零切片（按第一个指标）为

$$
 S_a=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad S_b=\begin{pmatrix}1&0\\0&0\end{pmatrix},
$$

它们的任意非零线性组合 $\alpha S_a+\beta S_b=\begin{pmatrix}\beta&\alpha\\\alpha&0\end{pmatrix}$ 的行列式为 $-\alpha^2$，只有 $\alpha=0$ 时秩才可能为 1。因此该切片空间中的秩 1 矩阵全在一条直线上，不可能张开一个二维空间，矛盾。故 $\operatorname{rank}(W)\ge3$；另一方面 $W$ 的定义给出秩至多 3，所以精确秩为 3。结合展平下界与上面的极限，$\operatorname{\underline{rank}}(W)=2$。$\square$

> [!NOTE] 这说明什么
> 精确秩在取极限时不连续，而边界秩是“闭包后的秩”。第 5 章的谱点与第 8 章的渐近谱都更适合用边界秩/渐近秩来思考；这不是技术细节，而是后面所有渐近论证的出发点。

## 05 可执行实验

在不引入任何第三方库的情况下，可以利用[第 1 章实验](/01-tensor-spectrum/01-what-is-a-tensor)中的 `rank_over_q` 脚本函数核对本例的展平秩。把上面的 $W_A$ 输入该函数，会得到秩 2；这只能验证**下界**，不能代替上面的秩 3 证明。类似的精确展平计算还可以用于比较 $D(d)$ 和两两电线和（见第 4 章）。

如果要观察边界秩现象，可以数值计算 $F(t)/t$ 的简单张量分解：例如直接使用展开式

$$
 \frac{(a+tb)^{\otimes3}-a^{\otimes3}}{t}
 =W+tV+t^2b^{\otimes3},
$$

在 $t=10^{-1},10^{-2},10^{-3}$ 处观察它距离 $W$ 的系数变化；这只是数值直觉，不是证明。

## 06 形式化证明

**状态：待补（Lean 4）。** 本章尚未有可编译的 Lean 形式化。仓库的 `lean/TensorGeometry/Basic.lean` 只定义了最基础的三指标共享标签。若要把例 3.1 形式化，需要先形式化张量积、简单张量、秩与矩阵展平秩的关系（至少需要 Mathlib 的矩阵、有限和与子式工具）；在此之前，本章不声称有形式化验证。

## 07 例题与习题

1. 证明：简单张量的秩与边界秩都等于 1（零张量除外）。
2. 对 $W$ 构造一个秩至多 2 的张量族，使其极限为 $W$；再用展平秩解释为什么边界秩恰好是 2 而不是 1。
3. 证明任意张量满足 $\operatorname{rank}(T)\ge\max_A\operatorname{rank}T_A$，并举例说明等号可以不成立。

::: details 参考提示
1. 秩为 1 来自定义；边界秩至多为 1。再用展平秩得到下界 1。
2. 用 $F(t)/t$ 的展开；展平 $W_A$ 的秩为 2，故边界秩 $\ge2$。
3. 第一问是命题 3.1；第二问可用 $W$：其所有展平秩至多 2，而精确秩为 3。可进一步验证 $W$ 的三个展平秩都是 2。
:::

## 08 原始论文对照

| 教材内容 | 来源 | 位置 / 编号 | 核对状态 |
| --- | --- | --- | --- |
| 张量秩、简单张量与 $W$ 的例子 | *Arithmetic Tensor Geometry Done Right* | Ch. 1, pp. 14–18；Ch. 5, pp. 35–37 | 已核（PDF 2026-12-15 版；$W$ 的秩 3 在原书作为 Problem 5.4） |
| 边界秩、渐近谱背景 | Strassen (1988), *The asymptotic spectrum of tensors* | 待核 | 待核 |
| 展平秩下界与矩阵秩闭性 | Landsberg, *Tensors: Geometry and Applications* | 待核 | 待核 |
| 后续几何/谱应用 | OpenAI, ETH/ATG 论文与 Family 379 | 待核 | 论文声明 |

> [!WARNING] 研究状态
> 本章的 $W$ 例子与初等推导属于经典张量代数，不依赖尚未核对的 OpenAI 预印本结论。论文中的一般边界秩与渐近秩定理仍需按原文核对，不能把本章的初等结论外推为论文结论。
