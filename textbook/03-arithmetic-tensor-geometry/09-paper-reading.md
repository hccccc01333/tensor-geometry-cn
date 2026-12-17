---
title: "第 9 章 原始论文精读"
volume: 3
chapter: 9
status: draft
sources:
  - "OpenAI, *Arithmetic tensor geometry*（2026-12-11）"
  - "*Arithmetic Tensor Geometry Done Right*"
  - "Family 382，`lean/docs/382.md`"
verifiedAgainst: []
---

# 第 9 章 原始论文精读

## 01 数学直觉

ATG 主稿 104 页，核心不是单一技巧，而是一条从局部秩界到平面谱界、再到模比较和数论应用的流水线。阅读时要把“定义/假设—定量界—误差代价—应用”四栏分开，才不会被技术细节淹没。

## 02 可视化理解

论文的 Part 结构（按 2026-12-11 版目录）：Part I「Spectral functionals and shared indices」（§2 双误差秩界，§3 谱点与距离，§4 复制指标）；Part II「Comparing tensors with two kinds of error」（§5 模比较与欧氏平坦（affine flats），§6 高精度下的共享指标下界，§7 从边界数据恢复下界，§8 共享指标乘积的双误差界，主定理 Theorem 8.1）；Part III「Existence of modular spectral flats」（§9–15 构造模谱平坦）；Part IV「Tensor approximation over number fields」（§16–17 跨位置的谱界、域迹与矩阵乘积）；附录 A、B 讨论高斯割公式与带分数的外幂的谱值。

## 03 严格数学定义

精读前先写下对象：Y=Z+G+L（dyadic 格、整除格、Frobenius 误差）、平面站点集 S、$\Delta(S)$、兼容谱点与 $P(T)$、模比较 $\preceq_M$。切片秩 $\operatorname{sr}$ 来自英文导论 Ch. 12：它是由 `[AT]` Theorem 1.1 加上“按方向分组、两条线打包”推出的应用，不是这篇论文的章节。

## 04 逐步数学推导

**建议路线**：先读摘要/引言里的主定理（Theorem 1.1 平面谱泛函与双误差界、Theorem 8.1 共享标签的模近似、Corollary 1.2 每份下界等），再读英文导论 Ch. 8–13 的本科解释（本仓库第三卷各章）；然后回 ATG 论文按 Part 核对：Part I 的单割秩界与谱点，Part II 的模比较与 Theorem 8.1，Part III 的模谱平坦存在性，Part IV 的域迹与矩阵乘积。英文导论 Ch. 12 的切片秩界是从 `[AT]` Theorem 1.1 推出的应用，并非论文原有章节。原书导论注明第 10 章与 Part III 是预印本导读，不是独立验证；本仓库同样不把论文陈述当认证。

## 05 可执行实验

**阅读实验**：为每个定量定理记录：参数 (b,q,ε)、结论、误差项形状、证明用了哪些引理、Lean 文档是否覆盖。用 `errata/` 的模板记录冲突或疑问。

## 06 形式化证明

Family 382 Lean 文档给出形式化范围摘要；仅凭文档标题不能断言具体定理已被形式化。逐条核对前，本教材将相关表述一律标为“论文声明”。

## 07 例题与习题

1. 写出双误差定理中 θ=1−α−β 的三个分量，并说明各自来源。
2. 为什么模比较要求对每个 c 都存在误差分解，而不是只要求一个固定精度？

::: details 参考提示
1. α 来自 L 的 Frobenius 相对误差；β 来自 Z 的二进制分母占比；θ 是剩余几何杠杆。
2. 外层应用可能乘系数/求和，导致整除与小误差的损失随 n 线性增长；只有能要求任意高的精度率 c，`\preceq_M` 才能传递和支撑后续放大。
:::

## 08 原始论文对照

| 教材内容 | 来源 | 位置 / 编号 | 状态 |
| --- | --- | --- | --- |
| ATG 论文 | OpenAI, *Arithmetic tensor geometry*（2026-12-11） | 104 页；主定理编号待逐页核对 | 论文声明 |
| 本科导论对应的 ATG 部分 | *Arithmetic Tensor Geometry Done Right* | Ch. 8–13, pp. 50–83 | 已核（PDF 2026-12-15） |
| Lean 文档 | Family 382，`lean/docs/382.md` | 覆盖范围待核 | 待核 |
