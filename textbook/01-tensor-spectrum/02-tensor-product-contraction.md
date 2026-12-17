---
title: "第 2 章 张量积与张量收缩"
volume: 1
chapter: 2
status: sample
sources:
  - "Arithmetic Tensor Geometry Done Right, Ch. 1, pp. 14–18"
  - "OpenAI, Euclidean Geometry in the Asymptotic Spectrum of Tensors (2026-11-24)"
  - "Landsberg, Tensors: Geometry and Applications"
---

# 第 2 章 张量积与张量收缩

> [!INFO] 本章位置
> 上一章把张量定义为多重线性映射。本章研究两个向量空间的张量积、指标的合并与收缩，并用一个可交互实验把矩阵乘法放回张量语言。
>
> **前置**：[第 1 章](/01-tensor-spectrum/01-what-is-a-tensor)。**建议用时**：90–120 分钟（含实验）。

## 01 数学直觉

假设 Alice 记录一个 $i$ 指标（大小 $m$），Bob 记录一个 $k$ 指标（大小 $n$）。如果两人各自独立地选择数据，联合记录的所有可能值就是有序对 $(i,k)$：一共 $m\times n$ 种。

“把两组独立指标放在一起、再按站点重排”的代数版本，就是**张量积**。如果另一组数据共享同一个 $k$，那么把 $k$ 的所有可能值“加掉”，就得到**收缩**。矩阵乘法正是一个例子：

$$
 C_{ij}=\sum_{k=1}^{n}A_{ik}B_{kj}.
$$

这里 $i,j$ 是外部指标，$k$ 是共享指标。求和的代价是真实的：按朴素算法，需要 $mnp$ 次标量乘法和 $mp(n-1)$ 次标量加法。

先看一个具体的张量积。取 $u=(1,2)^{\mathsf T}$、$v=(3,4)^{\mathsf T}$，在标准基下
$$
 u\otimes v
 =\begin{pmatrix}
 u_1v_1 & u_1v_2\\
 u_2v_1 & u_2v_2
 \end{pmatrix}
 =\begin{pmatrix}3&4\\6&8\end{pmatrix}.
$$
它的 $(i,j)$ 坐标是 $u_i v_j$。注意 $V\otimes W$ 不是集合的笛卡尔积：它的维数是 $mn$，元素是符号 $e_i\otimes f_j$ 的线性组合，而不只是有序对；严格含义由下节的泛性质给出。

把若干张量放在图的不同顶点，把被收缩的指标画成边，并把未被收缩的指标画成伸出去的“腿”，就得到**张量网络**。下一章以后，张量网络会被用来表示局部映射、张量幂和划界；本章先建立最基本的两个操作：张量积与收缩。

## 02 可视化理解

下面的交互实验直接实现“二阶张量沿共享指标 $k$ 收缩”。两个矩阵分别是

$$
 A=(A_{ik})_{\substack{1\le i\le m\\1\le k\le n}},
 \qquad
 B=(B_{kj})_{\substack{1\le k\le n\\1\le j\le p}}.
$$

<TensorContractionLab />

可以尝试三件事：

1. 保持 $i=2,k=3,j=2$，观察结果形状为什么是 $2\times2$，以及乘法次数为什么是 $12$、加法次数为什么是 $8$；
2. 把 $n$ 改成 1：共享指标只有一个取值，结果仍可计算，但不再需要任何加法；
3. 点击“从 $k=1$ 开始”，用“下一步”逐步看矩阵如何按 $k$ 切片累积。

## 03 严格数学定义

### 定义 2.1（向量空间的张量积）

设 $V,W$ 是域 $K$ 上的有限维向量空间。一个 **张量积** 由向量空间 $V\otimes W$ 与双线性映射

$$
 \otimes:V\times W\longrightarrow V\otimes W,\qquad (v,w)\longmapsto v\otimes w
$$

组成，满足如下**泛性质**：对任意向量空间 $U$ 与任意双线性映射 $f:V\times W\to U$，存在唯一线性映射 $\widetilde f:V\otimes W\to U$ 使

$$
 \widetilde f(v\otimes w)=f(v,w)\qquad(\forall v\in V,\ w\in W).
$$

有限维时，张量积可以用基显式构造。取 $V$ 的基 $\{e_i\}_{i=1}^m$、$W$ 的基 $\{f_j\}_{j=1}^n$，令 $V\otimes W$ 为形式符号 $e_i\otimes f_j$ 张成的 $mn$ 维空间，定义 $\otimes$ 为双线性延拓。可以验证它满足泛性质。下一节会给出证明。

### 定义 2.2（张量积的坐标）

若 $v=\sum_i v_i e_i\in V$，$w=\sum_j w_j f_j\in W$，则

$$
 v\otimes w=\sum_{i=1}^m\sum_{j=1}^n v_iw_j\,e_i\otimes f_j,
 \qquad
 (v\otimes w)_{ij}=v_iw_j.
$$

对多个空间有同样的公式：

$$
 (u_1\otimes\cdots\otimes u_s)_{i_1\cdots i_s}
 =(u_1)_{i_1}\cdots(u_s)_{i_s}.
$$

### 定义 2.3（张量收缩）

设线性空间 $W$ 与其对偶空间 $W^*$ 之间有自然配对 $\langle\alpha,w\rangle=\alpha(w)$。若张量 $T$ 有一个属于 $W^*$ 的指标、张量 $S$ 有一个属于 $W$ 的指标，则在这两个指标上**收缩**得到 $T\circ S$：在任意一组对偶基 $\{\varepsilon_a\}$、$\{e_a\}$ 下，

$$
 (T\circ S)_{I,J}=\sum_a T_{I,a}S_{a,J},
$$

其中 $I$ 表示 $T$ 其余指标的合并，$J$ 表示 $S$ 其余指标的合并。这个定义与基的选择无关（证明见下一节）。

**矩阵乘法是特例。** 将 $A$ 看作 $V\otimes W^*$ 中的张量、$B$ 看作 $W\otimes U^*$ 中的张量，则

$$
 C_{ij}=\sum_{k=1}^n A_{ik}B_{kj}
$$

是 $A$ 与 $B$ 在共享指标 $k$ 上的收缩。

> [!NOTE] 不引入度量
> 这里只要求一个指标属于 $W^*$、另一个属于 $W$，不需要内积，也不需要“升降指标”。在选定基后，上下指标都写成了普通系数下标；只要记住哪一个位置参与配对即可。

> [!NOTE] 记号约定：向量因子与对偶因子
> 第 1 章把张量写成 $V_1\otimes\cdots\otimes V_s$ 中的元素，输入是 $V_k^*$；本章把矩阵 $A$ 看作 $V\otimes W^*$ 中的张量、$B$ 看作 $W\otimes U^*$ 中的张量，收缩时正好把一个 $W^*$ 因子和一个 $W$ 因子配对。坐标里统一把对偶因子的指标也写成下标（例如 $A_{ik}$ 中的 $k$ 来自 $W^*$），要靠位置和上下文区分；出现同名指标求和时，它必然是一个对偶指标与一个向量指标配对。

## 04 逐步数学推导

### 为什么收缩与基的选择无关

设 $\{e_a\}$ 与 $\{e'_a\}$ 是 $W$ 的两组基，对应的对偶基为 $\{\varepsilon^a\}$ 与 $\{\varepsilon'^a\}$。把基变换写成
$e'_a=\sum_b P_{ba}e_b$。由对偶基的条件 $\varepsilon'^a(e'_b)=\delta^a_b$ 可得 $\varepsilon'^a=\sum_c Q_{ac}\varepsilon^c$，其中 $Q=P^{-1}$。于是
$$
 \begin{aligned}
 \sum_a T(\ldots,\varepsilon'^a,\ldots)\,S(\ldots,e'_a,\ldots)
 &=\sum_{a,b,c}Q_{ac}P_{ba}\,
   T(\ldots,\varepsilon^c,\ldots)\,S(\ldots,e_b,\ldots)\\
 &=\sum_b T(\ldots,\varepsilon^b,\ldots)\,S(\ldots,e_b,\ldots),
 \end{aligned}
$$
因为 $\sum_a P_{ba}Q_{ac}=\delta_{bc}$。计算只用了对偶基的求值配对 $\varepsilon^a(e_b)=\delta^a_b$，没有用到内积，这就是“收缩不依赖内积、也不依赖基”的原因。

### 命题 2.1（张量积的泛性质）

按基构造的 $V\otimes W$ 满足定义 2.1。

**证明。** 令 $V\otimes W$ 以符号 $e_i\otimes f_j$（$1\le i\le m,1\le j\le n$）为基。定义

$$
 \Bigl(\sum_i v_i e_i\Bigr)\otimes\Bigl(\sum_j w_j f_j\Bigr)
 :=\sum_{i,j}v_iw_j(e_i\otimes f_j).
$$

它显然是双线性的。给定双线性 $f:V\times W\to U$，定义一个线性映射 $\widetilde f$ 在基上的值为

$$
 \widetilde f(e_i\otimes f_j):=f(e_i,f_j).
$$

由线性延拓，$\widetilde f$ 唯一。对任意 $v=\sum_iv_ie_i$、$w=\sum_jw_jf_j$，由 $f$ 的双线性，

$$
 \widetilde f(v\otimes w)
 =\sum_{i,j}v_iw_j\widetilde f(e_i\otimes f_j)
 =\sum_{i,j}v_iw_j f(e_i,f_j)
 =f(v,w).
$$

因此存在性成立；由于 $e_i\otimes f_j$ 张成整个空间，唯一性也成立。$\square$

作为推论，$\dim(V\otimes W)=mn$，且简单张量 $e_i\otimes f_j$ 构成一组基。这与上一章的命题 1.1 一致。

### 命题 2.2（矩阵乘法就是收缩）

设 $A=(A_{ik})$ 为 $m\times n$ 矩阵，$B=(B_{kj})$ 为 $n\times p$ 矩阵。定义 $C=AB$ 为

$$
 C_{ij}=\sum_{k=1}^n A_{ik}B_{kj}\qquad(1\le i\le m,\ 1\le j\le p).
$$

则计算所有 $C_{ij}$ 需要 $mnp$ 次标量乘法和 $mp(n-1)$ 次标量加法。

**证明。** 固定 $i$ 和 $j$：

$$
 C_{ij}=A_{i1}B_{1j}+A_{i2}B_{2j}+\cdots+A_{in}B_{nj}.
$$

这一项包含 $n$ 个乘积和 $n-1$ 次加法。这样的 $(i,j)$ 共有 $mp$ 对，所以乘法和加法总数分别为

$$
 mp\cdot n=mnp,\qquad mp\cdot(n-1).
$$

当 $n=1$ 时加法次数为 0，因为只有一项 $A_{i1}B_{1j}$。$\square$

### 例题 2.1（按定义算一个 $2\times2$ 结果）

取实验中的默认矩阵

$$
 A=\begin{pmatrix}-1&-1&0\\0&-4&-4\end{pmatrix},
 \qquad
 B=\begin{pmatrix}3&0\\-2&0\\3&-1\end{pmatrix}.
$$

逐项计算：

$$
 \begin{aligned}
 C_{11}&=(-1)\cdot3+(-1)\cdot(-2)+0\cdot3=-1,\\
 C_{12}&=(-1)\cdot0+(-1)\cdot0+0\cdot(-1)=0,\\
 C_{21}&=0\cdot3+(-4)\cdot(-2)+(-4)\cdot3=-4,\\
 C_{22}&=0\cdot0+(-4)\cdot0+(-4)\cdot(-1)=4.
 \end{aligned}
$$

因此 $C=\begin{pmatrix}-1&0\\-4&4\end{pmatrix}$。乘法次数 $2\cdot3\cdot2=12$，加法次数 $2\cdot2\cdot(3-1)=8$。

## 05 可执行实验

交互实验的 TypeScript 计算核心位于 `experiments/interactive/tensorContraction.ts`。同一条计算有一个不依赖第三方库的 Python 版本：

```bash
python experiments/python/tensor_contraction.py
```

实际输出（2026-12-16 运行）：

```text
A =
  [-1, -1, 0]
  [0, -4, -4]
B =
  [3, 0]
  [-2, 0]
  [3, -1]
C = A @ B =
  [-1, 0]
  [-4, 4]
result shape: 2 x 2
scalar multiplications: 12 (2 x 3 x 2)
scalar additions: 8 (2 x 2 x max(3 - 1, 0))
```

修改参数：

```bash
python experiments/python/tensor_contraction.py 4 5 3
```

对应交互实验中的 $m=4,n=5,p=3$。两个版本使用同一个确定性伪随机生成器；矩阵元素只用于观察结构，不代表任何应用数据。

## 06 形式化证明

**状态：待补（Lean 4）。**

本章的严格定义与命题已在纸面上给出，但矩阵乘法与操作次数的 Lean 形式化需要 Mathlib 的 `Matrix`、`Fin.sum_univ_castSucc` 等有限和工具，当前仓库尚未完成相应工程。形式化路线是：

1. 固定 $m,n,p:\mathbb N$，用 `Matrix (Fin m) (Fin n) ℚ` 表示 $A$，`Matrix (Fin n) (Fin p) ℚ` 表示 $B$；
2. 用 `Matrix.mul` 定义 $C=AB$；
3. 证明 `C i j = ∑ k, A i k * B k j`（`rfl`）；
4. 用有限和归纳证明在 $n$ 变化时“乘法项数 $=mnp$”“加法次数 $=mp(n-1)$”。

在完成并经过 CI 编译前，本章**不**声称有 Lean 验证。已能编译的最小形式化见 `lean/TensorGeometry/Basic.lean`（只覆盖共享标签的坐标数组模型与两行性质）。

## 07 例题与习题

### 例题 2.2

计算

$$
 \begin{pmatrix}1&2\\3&4\end{pmatrix}
 \begin{pmatrix}5&6\\7&8\end{pmatrix}
 =C,
$$
并统计乘法和加法次数。

**解。**

$$
 C=\begin{pmatrix}
 1\cdot5+2\cdot7 & 1\cdot6+2\cdot8\\
 3\cdot5+4\cdot7 & 3\cdot6+4\cdot8
 \end{pmatrix}
 =\begin{pmatrix}19&22\\43&50\end{pmatrix}.
$$

$m=n=p=2$，乘法次数 $2\cdot2\cdot2=8$，加法次数 $2\cdot2\cdot(2-1)=4$。$\square$

### 习题 2

1. 若 $m=2,n=4,p=3$，求朴素矩阵乘法的标量乘法与加法次数。
2. 设 $T_{ijk}$ 是 $2\times3\times2$ 张量，$v_k$ 是长度为 3 的向量。写出 $T$ 与 $v$ 在 $k$ 指标上收缩后的形状，并分别统计乘法和加法次数。
3. 设 $A$ 是 $m\times n$ 矩阵，$B$ 是 $n\times p$ 矩阵，$v$ 是 $p$ 维列向量。分别展开 $(AB)v$ 与 $A(Bv)$ 的分量，说明它们为什么相等；这对应张量网络中收缩顺序的什么性质？
4. 如果把共享指标 $k$ 的求和改成不求和，$A_{ik}$ 与 $B_{kj}$ 会得到怎样的四指标对象？由哪些指标构成？

::: details 参考答案
1. 乘法 $2\cdot4\cdot3=24$；加法 $2\cdot3\cdot(4-1)=18$。
2. 收缩后为 $2\times2$ 矩阵 $C_{ij}=\sum_{k=1}^3T_{ijk}v_k$。乘法次数 $2\cdot2\cdot3=12$，加法次数 $2\cdot2\cdot(3-1)=8$。
3. 第一个表达式的第 $i$ 个分量为
   $$
   \bigl((AB)v\bigr)_i=\sum_j\Bigl(\sum_k A_{ik}B_{kj}\Bigr)v_j
   =\sum_{j,k}A_{ik}B_{kj}v_j,
   $$
   第二个表达式的第 $i$ 个分量为
   $$
   \bigl(A(Bv)\bigr)_i=\sum_k A_{ik}\Bigl(\sum_j B_{kj}v_j\Bigr)
   =\sum_{k,j}A_{ik}B_{kj}v_j.
   $$
   两者相等来自线性映射复合的结合律（矩阵乘法结合律）。在张量网络中，沿不同边先后收缩得到同一个最终张量，但计算代价可能不同。
4. 两个矩阵的指标分别是 $(i,k_1)$ 与 $(k_2,j)$。不求和时得到四指标张量
   $D_{i\,k_1\,j\,k_2}=A_{i k_1}B_{k_2 j}$，即外积 $A\otimes B$；两个 $k$ 位置不再配对，成为各自独立的指标。
:::

## 08 原始论文对照

| 教材位置 | 来源 | 核对状态 |
| --- | --- | --- |
| 张量积、张量在同一站点上的乘法、$T^{\otimes n}$ | *Arithmetic Tensor Geometry Done Right*, Ch. 1, pp. 16–17 | 已核（PDF 版本 2026-12-15） |
| 张量网络记法与“局部映射”图示 | OpenAI, *Euclidean Geometry in the Asymptotic Spectrum of Tensors* | 待核（具体章节） |
| 矩阵乘法的张量网络表示与复杂度应用 | Family 379, *The matrix multiplication exponent is nine fourths* 等 | 待核（第六卷展开） |

> [!WARNING] 研究状态
> 本交互实验是**教学性实现**，用于展示二阶张量收缩；它的“朴素算法次数”不涉及任何快速矩阵乘法算法，也不构成复杂性结论。原始论文中的张量积约定、局部映射与张量网络记法需在第二卷精读时逐项核对。

### 接下来

第一卷下一章将讨论张量秩与边界秩，以及为什么“精确秩”在误差和渐近比较下不够用。
