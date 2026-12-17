---
title: "第 1 章 张量是什么"
volume: 1
chapter: 1
status: sample
sources:
  - "Arithmetic Tensor Geometry Done Right, Ch. 1, pp. 14–18"
  - "Strassen, The asymptotic spectrum of tensors (1988)"
  - "Landsberg, Tensors: Geometry and Applications"
---

# 第 1 章 张量是什么

> [!INFO] 本章位置
> 第一卷只做一件事：补齐后五卷共用的语言。本章先把“张量”说清楚；下一章把张量积、指标收缩与交互实验连起来。
>
> **前置**：线性代数中的向量空间、基、线性映射与矩阵。**建议用时**：60–90 分钟。

## 01 数学直觉

矩阵可以看作某个线性映射的坐标表示。选定定义域和值域的基后，第 $i$ 行第 $j$ 列的元素记录了第 $j$ 个基向量在像中沿第 $i$ 个基方向的坐标。这里 $i,j$ 只是离散的基向量编号，谈不上矩阵元素“对指标线性”；真正具有线性性质的是这个矩阵所表示的映射。

当一个线性对象同时涉及三个或更多向量空间时，就需要多个指标一起记录它的坐标。每个指标所属的独立位置称为一个**站点**（site）：一个站点对应一个向量空间，也对应一个指标。三阶张量有三个站点；若同一个指标同时出现在若干站点上，就称它为这些站点**共享的指标**。

先看一个最简单的三站点例子。设三位读者 $A,B,C$ 各选一个比特；为了和后面基的编号一致，把比特 0、1 改写为 1、2（下文 $i,j,k\in\{1,2\}$），并把第 $r$ 个基向量记作 $e_r$。记录

$$
 T_{ijk}=
 \begin{cases}
 1,& i=j=k,\\
 0,& \text{其他情形}.
 \end{cases}
$$

这个 $2\times2\times2$ 的数表记录“三人是否拿到同一个比特”。它有三个指标，每个指标分别属于一个站点。若把每个站点看作一个向量空间，那么张量就是一个“对每个站点的输入分别线性的量”。

这里有两点与矩阵不同：

1. **指标有归属。** 改变第一个站点的基，只会按第一个指标混合条目；不能随便把三个指标混在一起。这个局部性会在后面变成“局部映射”和“割秩”。
2. **简单张量不是全部。** 对矩阵，秩为 1 的矩阵可以写成列向量乘行向量；对三个指标，最自然的简单对象是三个向量的张量积，但很多重要张量不能写成单个这样的乘积，只能写成若干乘积之和。

本章的目标是给这两点一个精确写法。

## 02 可视化理解

下图把上面的三位读者一致性张量画成两张 $2\times2$ 的“切片”。固定第三个指标 $k$，就得到一张矩阵切片。

![三站点比特一致性张量的两个切片](/figures/tensor-slices.svg)

读图方式：

- 第一张切片 $k=1$ 中，只有 $(i,j)=(1,1)$ 的位置是 1；
- 第二张切片 $k=2$ 中，只有 $(i,j)=(2,2)$ 的位置是 1；
- 因此整个张量只有 $(1,1,1)$ 和 $(2,2,2)$ 两个非零坐标。

用符号写，

$$
 D_{ABC}(2)=e_1\otimes e_1\otimes e_1+e_2\otimes e_2\otimes e_2,
$$

其中每个 $e_r$ 都是相应站点标准基中的第 $r$ 个向量。这个张量是两个简单张量之和；下一章会解释 $\otimes$ 的严格含义。

## 03 严格数学定义

设 $K$ 是域（本教材主要在 $K=\mathbb R$ 或 $\mathbb C$ 上工作），$V_1,\dots,V_s$ 是 $K$ 上的有限维向量空间。对每个 $k$ 记 $V_k^*=\operatorname{Hom}_K(V_k,K)$ 为其对偶空间。

先说明为什么输入用 $V_k^*$。取 $V=\mathbb R^2$，$V$ 上的一个**线性泛函**就是形如
$$
 \alpha(x,y)=ax+by\qquad(a,b\in\mathbb R)
$$
的映射：它接收一个向量 $(x,y)$，输出一个数。所有这样的 $\alpha$ 构成 $V^*$。可以把 $\alpha$ 想成一个“读数规则”；在单个站点上，张量接收一个这样的读数规则并输出一个数。对多个站点，张量分别接收每个站点的一个线性泛函，输出一个数，这就是下面“多重线性”的含义。特别地，$V$ 的一组基 $\{e_i\}$ 决定了对偶基 $\{\varepsilon^i\}$，它满足 $\varepsilon^i(e_j)=\delta^i_j$；于是张量在对偶基元组 $(\varepsilon^{i_1},\dots,\varepsilon^{i_s})$ 处的值就是坐标 $T_{i_1\cdots i_s}$。

**定义 1.1（张量）**。一个 **$s$ 阶张量**（每个站点一个指标）是一个多重线性映射

$$
 T:V_1^*\times\cdots\times V_s^*\longrightarrow K,
$$

即固定任意 $s-1$ 个自变量后，$T$ 关于剩下的自变量是线性的。全体这样的多重线性映射构成一个 $K$-向量空间，记作

$$
 V_1\otimes\cdots\otimes V_s.
$$

对每个 $V_k$ 取一组基 $\{e^{(k)}_{i_k}\}_{i_k=1}^{d_k}$，并令 $\{\varepsilon^{(k)}_{i_k}\}$ 为对偶基。令

$$
 T_{i_1\cdots i_s}
 :=T\bigl(\varepsilon^{(1)}_{i_1},\dots,\varepsilon^{(s)}_{i_s}\bigr).
$$

若 $\alpha^{(k)}=\sum_{i_k}a^{(k)}_{i_k}\varepsilon^{(k)}_{i_k}\in V_k^*$，则由多重线性，

$$
 T(\alpha^{(1)},\dots,\alpha^{(s)})
 =\sum_{i_1,\dots,i_s}T_{i_1\cdots i_s}
 a^{(1)}_{i_1}\cdots a^{(s)}_{i_s}. \tag{1.1}
$$

因此，选定每个站点的基后，$T$ 与 $s$-维数组 $\{T_{i_1\cdots i_s}\}$ 一一对应。

**定义 1.2（简单张量）**。对 $u_k\in V_k$，定义多重线性映射

$$
 (u_1\otimes\cdots\otimes u_s)(\alpha^{(1)},\dots,\alpha^{(s)})
 :=\alpha^{(1)}(u_1)\cdots\alpha^{(s)}(u_s).
$$

它称为简单张量（或纯张量）；其坐标是

$$
 (u_1\otimes\cdots\otimes u_s)_{i_1\cdots i_s}
 =(u_1)_{i_1}\cdots(u_s)_{i_s}. \tag{1.2}
$$

**定义 1.3（张量秩）**。张量 $T$ 的**秩**是使

$$
 T=\sum_{r=1}^{R}u^{(1)}_r\otimes\cdots\otimes u^{(s)}_r
$$

成立的最小非负整数 $R$，记作 $\operatorname{rank}(T)$。约定零张量的秩为 0。

### 三个基本对应

- $s=0$：多重线性映射就是标量；本教材不对标量秩作实质约定；
- $s=1$：$\operatorname{Hom}_K(V^*,K)\cong V$，就是向量；
- $s=2$：$V^*\times W^*\to K$ 的多重线性映射就是双线性形式，选定基后就是矩阵。

> [!NOTE] 关于标量秩的约定
> 不同文献对“标量的张量秩”约定不同。本教材只需用到 $s\ge2$ 的非零张量秩。简单张量的秩为 1；零张量的秩为 0。这里不对标量秩作实质使用。

## 04 逐步数学推导

### 命题 1.1（维数公式）

若 $\dim_K V_k=d_k$，则

$$
 \dim_K(V_1\otimes\cdots\otimes V_s)=\prod_{k=1}^s d_k.
$$

**证明。** 由 (1.1)，多重线性映射 $T$ 被它在 $d_1\cdots d_s$ 个对偶基元组上的取值唯一确定。反之，任意指定这些值，再用 (1.1) 定义 $T$，得到一个多重线性映射。更具体地，简单张量

$$
 e^{(1)}_{i_1}\otimes\cdots\otimes e^{(s)}_{i_s}
$$

在这些对偶基元组上的取值是 Kronecker 符号 $\prod_k\delta_{i_k,j_k}$，所以它们线性无关；而 (1.1) 又说明它们张成整个空间。因此这 $d_1\cdots d_s$ 个简单张量构成一组基。$\square$

### 命题 1.2（矩阵作为二阶张量）

在 $s=2$ 时，固定 $V,W$ 的基。简单张量 $u\otimes v$ 对应矩阵

$$
 M_{ij}=u_i v_j.
$$

因此二阶张量就是矩阵，秩就是矩阵秩；非零纯张量恰好是秩 1 矩阵。

**证明。** (1.2) 直接给出 $M_{ij}=u_iv_j$。若 $u\neq0$ 且 $v\neq0$，则第 $i$ 行为 $u_i v^{\mathsf T}$，所以行空间由 $v^{\mathsf T}$ 张成，秩为 1。反过来，若 $M\neq0$ 的秩为 1，取一个非零列 $u$，每一列都是它的倍数，故存在行向量 $v^{\mathsf T}$ 使 $M=uv^{\mathsf T}$。$\square$

**推论。** 在 $\mathbb R$ 上，$2\times2$ 单位矩阵 $I_2=\begin{pmatrix}1&0\\0&1\end{pmatrix}$ 不是简单张量，因此 $\operatorname{rank}(I_2)=2$。

**证明。** 若 $I_2=u\otimes v$，则 $u_1v_1=1$ 且 $u_2v_2=1$，所以 $u_1,v_2\neq0$。于是 $(u\otimes v)_{12}=u_1v_2\neq0$，与 $I_2$ 的右上角为 0 矛盾。另一方面 $I_2$ 是二阶张量，其矩阵秩为 2，正好等于张量秩。$\square$

同样的论证对任意域和任意维数 $d\ge2$ 成立：$I_d$ 的矩阵秩为 $d$，不是简单张量。一般地，若 $I_d=u\otimes v$，则对角线上 $u_iv_i=1$，故所有 $u_i,v_i\ne0$；取 $i\ne j$ 得 $0=(u\otimes v)_{ij}=u_iv_j\ne0$，矛盾。注意 $d=1$ 时 $I_1=[1]$ 是简单张量，所以条件 $d\ge2$ 不可省略。与之相对，全 1 矩阵

$$
 \begin{pmatrix}1&1\\1&1\end{pmatrix}
 =(1,1)^{\mathsf T}(1,1)
$$

是简单张量。

### 命题 1.3（一致性张量不是简单张量）

对 $d\ge2$，

$$
 D(d)=\sum_{i=1}^d e_i\otimes e_i\otimes e_i
$$

不能写成一个简单张量 $a\otimes b\otimes c$。

**证明。** 假设 $D(d)=a\otimes b\otimes c$。由 $(D(d))_{iii}=1$ 得 $a_ib_ic_i=1$，故对每个 $i$ 都有 $a_i,b_i,c_i\neq0$。取 $i\neq j$（$d\ge2$），则 $(a\otimes b\otimes c)_{iij}=a_ib_ic_j\neq0$，但 $D(d)_{iij}=0$，矛盾。$\square$

这给出 $D(d)$ 秩的下界 2；而定义本身（即 $d$ 个简单张量之和）给出上界 $d$。这里不需要它的精确秩；后续在讨论展平与割秩时，会用更一般的工具证明精确秩等于 $d$。

## 05 可执行实验

本章的可执行实验放在纯标准库 Python 脚本中，不需要安装任何第三方包：

```bash
python experiments/python/tensor_basics.py
```

脚本枚举乘积基、用有理数上的高斯消元精确计算矩阵秩，并检查 $I_2$ 与全 1 矩阵。实际输出：

```text
== Tensor product dimensions ==
dims=(2,): dimension=2, product basis size=2
  basis: (0,), (1,)
dims=(2, 2): dimension=4, product basis size=4
  basis: (0, 0), (0, 1), (1, 0), (1, 1)
dims=(2, 3): dimension=6, product basis size=6
  basis: (0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2)
dims=(2, 2, 2): dimension=8, product basis size=8

== Rank-one or not? ==
I_2: rank=2, simple tensor=False
all-ones 2x2: rank=1, simple tensor=True
I_3: rank=3, simple tensor=False

== 2x2x2 agreement tensor ==
k=1: [[1, 0], [0, 0]]
k=2: [[0, 0], [0, 1]]
nonzero coordinates: [(0, 0, 0), (1, 1, 1)]
```

打开 `experiments/python/tensor_basics.py` 可以修改维数与矩阵，再运行一次。程序中的下标从 0 开始（Python 习惯），正文从 1 开始，两者只是重新编号。注意：这是对有限例子的精确计算，不替代命题 1.1–1.3 的一般证明。

## 06 形式化证明

本章只把最基本的“共享标签”放进 Lean 4，不声称形式化了整章。需要特别说明：下面的 `SharedLabelArray` 是**固定基下共享标签张量的坐标数组模型**（三维自然数数组），不是第 1 章定义的抽象多重线性映射；它没有形式化张量积、基变换或张量秩。代码在仓库的 `lean/TensorGeometry/Basic.lean`：

```lean
namespace TensorGeometry

/-- Coordinate array model of a 3-way shared-label tensor:
format `d × d × d` with natural-number entries (fixed standard basis). -/
abbrev SharedLabelArray (d : Nat) := Fin d → Fin d → Fin d → Nat

/-- The shared-label tensor: 1 on the diagonal and 0 elsewhere. -/
def sharedLabel (d : Nat) : SharedLabelArray d :=
  fun i j k => if i = j ∧ j = k then 1 else 0

@[simp] theorem sharedLabel_on_diagonal (d : Nat) (i : Fin d) :
    sharedLabel d i i i = 1 := by
  simp [sharedLabel]

theorem sharedLabel_off_diagonal (d : Nat) {i j k : Fin d}
    (h : ¬ (i = j ∧ j = k)) : sharedLabel d i j k = 0 := by
  simp [sharedLabel, h]

end TensorGeometry
```

**验证范围**：只定义三指标共享标签并证明对角/非对角两行性质；没有定义张量积、秩或任意多重线性映射。编译方式与 Lean 版本见 `lean/README.md`。

## 07 例题与习题

### 例题 1.1

设 $u=(1,2)\in\mathbb R^2$，$v=(3,4,5)\in\mathbb R^3$。求简单张量 $u\otimes v$ 的矩阵，并求其秩。

**解。** 由 (1.2)，

$$
 M_{ij}=u_iv_j
 =\begin{pmatrix}3&4&5\\6&8&10\end{pmatrix}.
$$

第二行是第一行的 2 倍，行秩为 1，所以 $M$ 的秩为 1。$\square$

### 习题 1

1. 若 $\dim V=2,\dim W=3,\dim U=4$，求 $\dim(V\otimes W\otimes U)$，并写出乘积基的一般形式。
2. 判断矩阵 $\begin{pmatrix}1&2\\2&4\end{pmatrix}$ 是否为简单张量。若是，写出一个分解。
3. 对一致性张量 $D(3)=e_1^{\otimes3}+e_2^{\otimes3}+e_3^{\otimes3}$，把第一个指标 $i$ 作为行、把 $(j,k)$ 作为列，写出 $3\times9$ 矩阵，并求它的秩。
4. 证明：若 $T\neq0$ 是简单张量，则 $\operatorname{rank}(T)=1$；反之，秩为 1 的非零张量一定是简单张量。

::: details 参考答案
1. 维数为 $2\cdot3\cdot4=24$；乘积基为 $e^{(1)}_{i_1}\otimes e^{(2)}_{i_2}\otimes e^{(3)}_{i_3}$，其中 $i_1\in\{1,2\},i_2\in\{1,2,3\},i_3\in\{1,2,3,4\}$。
2. 是简单张量，例如 $(1,2)^{\mathsf T}(1,2)$，行列式为 $4-4=0$ 且矩阵非零，秩 1。
3. 行指标 $i=1,2,3$，列按 $(1,1),(1,2),(1,3),(2,1),\dots,(3,3)$。只有 $(i,(i,i))$ 处为 1，其余为 0。三行非零且支撑互不相交，因此线性无关，秩为 3。
4. 简单张量的定义给出秩至多 1；非零使秩至少 1，所以为 1。反之，秩为 1 意味着它是恰好一个简单张量之和，而“一个简单张量”就是简单张量本身。
:::

## 08 原始论文对照

本章是之后所有卷的预备章，不依赖任何尚未核对的研究定理。主要对照如下：

| 教材位置 | 来源 | 核对状态 |
| --- | --- | --- |
| 简单张量、局部映射、$D_I(d)$ 的记号 | *Arithmetic Tensor Geometry Done Right*, Ch. 1, pp. 14–18 | 已核（PDF 版本 2026-12-15） |
| 张量秩与简单张量 | Landsberg, *Tensors: Geometry and Applications*；Strassen (1988) | 仅作标准背景，页码待补 |
| $(e_i)$ 对应共享标签的写法 | OpenAI, *Euclidean Geometry in the Asymptotic Spectrum of Tensors* / *Arithmetic Tensor Geometry* | 待核（具体章节与定理编号） |

> [!WARNING] 研究状态
> OpenAI 的论文与 Lean 文档中的具体定理编号、版本和覆盖范围尚未在编写本章时逐条核对。它们会在第二、三卷及第六卷的相应章节精确登记；本章不引用这些研究结论。

### 接下来

下一章把 $\otimes$ 本身作为研究对象：两个向量空间的张量积怎样构造，为什么它有泛性质，指标收缩为什么是张量积上的线性运算；并提供一个可交互的矩阵收缩实验。
