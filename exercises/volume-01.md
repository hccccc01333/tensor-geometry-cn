# 第一卷样章习题与详解

对应[第一卷 · 张量与渐近谱](../textbook/01-tensor-spectrum/index.md)第 1–2 章。

## 第 1 章 张量是什么

### 习题 1.1（基础计算）

若 $\dim V=2,\dim W=3,\dim U=4$，求 $\dim(V\otimes W\otimes U)$，并写出乘积基的一般形式。

::: details 详解
由维数公式，$\dim(V\otimes W\otimes U)=2\cdot3\cdot4=24$。若 $\{e_i\},\{f_j\},\{g_k\}$ 分别是三组基，则乘积基为

$$
\{e_i\otimes f_j\otimes g_k:1\le i\le2,\ 1\le j\le3,\ 1\le k\le4\}.
$$
:::

### 习题 1.2（概念辨析）

判断矩阵 $\begin{pmatrix}1&2\\2&4\end{pmatrix}$ 是否为简单张量；若是，写出一个分解。

::: details 详解
是。它非零，且行列式 $1\cdot4-2\cdot2=0$，所以秩为 1：

$$
\begin{pmatrix}1&2\\2&4\end{pmatrix}
=\begin{pmatrix}1\\2\end{pmatrix}(1,2).
$$
:::

### 习题 1.3（基础计算）

对 $D(3)=e_1^{\otimes3}+e_2^{\otimes3}+e_3^{\otimes3}$，把第一个指标 $i$ 作为行、$(j,k)$ 作为列，写出 $3\times9$ 矩阵，并求它的秩。

::: details 详解
矩阵在 $(i,(i,i))$ 处为 1，其余为 0。三行非零且支撑互不相交，所以线性无关，秩为 3。
:::

### 习题 1.4（概念辨析）

证明：非零简单张量的秩为 1；非零秩 1 张量是简单张量。

::: details 详解
若非零简单张量 $T=u_1\otimes\cdots\otimes u_s$，按定义 $\operatorname{rank}(T)\le1$；由于 $T\neq0$，秩不能为 0，所以等于 1。反过来若秩为 1，按定义 $T$ 是恰好一个简单张量之和。
:::

### 习题 1.5（进阶）

证明 $2\times2\times2$ 的“三站点一致性张量” $D(2)$ 不能写成单个简单张量。

::: details 详解
假设 $D(2)=a\otimes b\otimes c$。由对角坐标 $D_{111}=D_{222}=1$ 得 $a_i,b_i,c_i\neq0$（$i=1,2$）。但 $D_{112}=0$，而 $(a\otimes b\otimes c)_{112}=a_1b_1c_2\neq0$，矛盾。
:::

## 第 2 章 张量积与张量收缩

### 习题 2.1（基础计算）

当 $m=2,n=4,p=3$ 时，朴素矩阵乘法需要多少次标量乘法与加法？

::: details 详解
乘法次数 $mnp=2\cdot4\cdot3=24$。每个结果位置有 $n$ 个乘积、$n-1=3$ 次加法，结果有 $mp=6$ 个位置，所以加法 $18$ 次。
:::

### 习题 2.2（基础计算）

设 $T_{ijk}$ 是 $2\times3\times2$ 张量，$v_k$ 是长度为 3 的向量。写出沿 $k$ 收缩后的形状，并统计乘法与加法次数。

::: details 详解
收缩得到 $2\times2$ 矩阵

$$
C_{ij}=\sum_{k=1}^{3}T_{ijk}v_k.
$$

乘法 $2\cdot2\cdot3=12$ 次，加法 $2\cdot2\cdot(3-1)=8$ 次。
:::

### 习题 2.3（概念辨析）

设 $A$ 是 $m\times n$ 矩阵，$B$ 是 $n\times p$ 矩阵，$v$ 是 $p$ 维列向量。分别展开 $(AB)v$ 与 $A(Bv)$ 的分量，说明它们为什么相等；这对应张量网络中收缩顺序的什么性质？

::: details 详解
$(AB)v$ 的第 $i$ 个分量为 $\sum_j(\sum_k A_{ik}B_{kj})v_j=\sum_{j,k}A_{ik}B_{kj}v_j$，而 $A(Bv)$ 的第 $i$ 个分量为 $\sum_k A_{ik}(\sum_j B_{kj}v_j)=\sum_{k,j}A_{ik}B_{kj}v_j$，两者相等。这来自线性映射复合的结合律（矩阵乘法结合律）。在张量网络中，先收缩哪条边不影响最终张量，但可能影响计算量。
:::

### 习题 2.4（概念辨析）

若把共享指标 $k$ 的求和改成不求和，结果对象有几个指标？请写出表达式。

::: details 详解
不再收缩时，两个 $k$ 指标都保留。若 $A$ 的指标是 $i,k_1$，$B$ 的指标是 $k_2,j$，则得到四指标张量

$$
D_{i\,k_1\,j\,k_2}=A_{i k_1}B_{k_2 j},
$$

即张量积（外积），有两个外部指标 $i,j$ 和两个独立指标 $k_1,k_2$。
:::

### 习题 2.5（计算）

用给定矩阵计算 $C=AB$：

$$
A=\begin{pmatrix}1&2\\3&4\end{pmatrix},\qquad
B=\begin{pmatrix}5&6\\7&8\end{pmatrix}.
$$

::: details 详解

$$
C=\begin{pmatrix}19&22\\43&50\end{pmatrix},
$$

乘法 8 次，加法 4 次（$m=n=p=2$）。
:::
