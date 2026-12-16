# 文献阅读路线与引用说明

本目录是面向读者的“怎么读文献”，机器可读的书目条目集中在 [`sources/references.bib`](../sources/references.bib)，来源登记在 [`sources/`](../sources/README.md)。

## 第一卷：张量与渐近谱

1. 张量基础：Landsberg, *Tensors: Geometry and Applications*；Kolda & Bader (2009)；
2. 渐近谱：Strassen (1988), *The asymptotic spectrum of tensors*；
3. 谱泛函与渐近复杂度：*Universal points in the asymptotic spectrum of tensors*（作者/年份/版本待核）+ 经典代数复杂性教材。

## 第二卷：欧氏张量几何

1. OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors*（Family 379）；
2. *Arithmetic Tensor Geometry Done Right*, Ch. 1–7；
3. 日英教材 `tensor-geometry` 的 ETG 页与交互实验；
4. 数学背景：Schneider, *Convex Bodies*；Burago 等, *A Course in Metric Geometry*。

## 第三卷：算术张量几何

1. OpenAI, *Arithmetic tensor geometry*（Family 382）；
2. *Arithmetic Tensor Geometry Done Right*, Ch. 8–13；
3. 社区修订站中的 ATG 修订（逐条核对）；
4. 数论背景：Gouvêa；Neukirch；Serre。

## 第四卷：阿代尔比较

1. OpenAI, *Adelic comparison for tensors and Hodge filtrations*（Family 382）；
2. *Arithmetic Tensor Geometry Done Right*, Ch. 13；
3. 数学背景：Neukirch；Weil；Bombieri & Gubler；Voisin。

## 第五卷：同时阿代尔比较

1. OpenAI, *Simultaneous adelic comparison and arithmetic tensor geometry*（2026-12-14）；
2. OpenAI, *Absolute spectral height inequalities on the projective line*（2026-12-14）；
3. Lean 范围文档 Family 385；
4. 与 Family 379/382/383/385 应用论文的交叉阅读。

## 第六卷：应用与前沿

- 复杂性：矩阵乘法、傅里叶变换、整数乘法、Valiant 层级（Family 379）；
- 组合：向日葵（Family 379）；
- 超越数论：Schanuel、奇 ζ 值、Mumford–Tate、$p$-adic Schanuel（Family 382）；
- 丢番图数论：abc、Vojta、Zilber–Pink（Family 383）；
- 解析数论：Dedekind ζ 的扩展黎曼猜想（Family 384）；
- 近期进展：Beal、Erdős–Mollin–Walsh、SAC、绝对谱高度（Family 385）。

## 引用规范

1. 优先引用原始论文/官方 Lean 文档，并写出**版本（日期或 commit）**与定理编号；
2. 引用教材时写出作者、书名、页码；英文导论注明“version checked 日期”；
3. 社区修订只作为审查或勘误来源，不取代原论文；
4. 不要引用本仓库的初稿作为已核证的数学依据；样章也只在明确标注“教学性解释”时引用；
5. 引用视频需写明标题、频道、日期、时间点与访问日期；目前视频均未审看；
6. 书目字段未核实时在 `references.bib` 的 `note` 中写 `待核`，不要编造卷号、页码或 DOI。

## BibTeX

使用 `sources/references.bib`。当前多数预印本条目用 `@misc`，URL 指向 OpenAI math 仓库或具体论文目录；后续将补入 commit hash 与 
`eprint`/`url` 的稳定版本。
