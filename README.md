# 张量几何：从入门到前沿

中文开源教材草稿，围绕 OpenAI 在 2026 年 11–12 月公开的那批张量几何手稿展开：欧氏张量几何（ETG）、算术张量几何（ATG）、阿代尔比较（AC）、同时阿代尔比较（SAC），以及相关的复杂性和数论应用。

在线版：<https://hccccc01333.github.io/tensor-geometry-cn/>

## 进度

六卷 53 章都已经有初稿，但完成度不一。第一卷的第 1、2 章写得相对细一些，当作样章；其余章节主要是论文导读：问题从哪来、用了哪些定义、主定理说什么、证明大致分几步，再配一些习题和出处。

需要说清楚的是，这些初稿没有经过完整审校。定理编号、页码和引用还没逐条核对，不少证明只写到思路，实验大多标着“规划中”，Lean 目录里目前只有第 1 章的一个最小示例。研究性内容一般标为“论文声明”或“待核”，不代表已经验证过。

本仓库不是 OpenAI 官方项目。原始预印本被 OpenAI 描述为研究数据、并非全部经过同行评议，引用时请回到原论文核对版本和定理。

PDF 目前只有一份 17 页的样章预览（第一卷 1–2 章）：

- [tensor-geometry-cn-preview-v0.1.pdf](textbook/public/downloads/tensor-geometry-cn-preview-v0.1.pdf)

## 六卷

| 卷 | 内容 | 章数 |
| --- | --- | ---: |
| [第一卷 · 张量与渐近谱](textbook/01-tensor-spectrum/index.md) | 张量积、秩与边界秩、限制、直和、半环、Strassen 渐近谱 | 8 |
| [第二卷 · 欧氏张量几何](textbook/02-euclidean-tensor-geometry/index.md) | 平均宽度、共享指标的价格、兼容平面测量、最优化 | 9 |
| [第三卷 · 算术张量几何](textbook/03-arithmetic-tensor-geometry/index.md) | $p$-adic 赋值、双误差分解、模比较、切片秩 | 9 |
| [第四卷 · 阿代尔比较](textbook/04-adelic-comparison/index.md) | 数域与局部域、乘积公式、高度、Hodge 滤过、张量比较 | 8 |
| [第五卷 · 同时阿代尔比较](textbook/05-simultaneous-comparison/index.md) | 多重局部约束、同时逼近、绝对谱高度 | 6 |
| [第六卷 · 数学应用与研究前沿](textbook/06-applications/index.md) | 矩阵乘法、傅里叶变换、Schanuel、abc、黎曼猜想等 | 13 |

完整章目在[教材总目录](textbook/00-introduction/curriculum.md)。这些章名目前仍是编写用的标题，有些只是按研究主题起的，后续会按原文中的实际定理和概念修改。

## 写法

每章大致分八块：数学直觉、可视化、严格定义、推导、实验、形式化、例题与习题、原始论文对照。之所以定成这样，是想让读者能分辨“论文说了什么”“教材补充了什么”“哪些还没核对”，而不只是看一段转述。

具体规则见[编写规范](textbook/00-introduction/writing-guide.md)。里面还记录了来源分级、确定性标记和几条约定的写法。实际执行得并不完全到位，初稿里肯定有前后不一致的地方，欢迎指出来。

## 现在能看的东西

- [第 1 章 张量是什么](textbook/01-tensor-spectrum/01-what-is-a-tensor.md) 和 [第 2 章 张量积与张量收缩](textbook/01-tensor-spectrum/02-tensor-product-contraction.md)：目前写得最细的两章
- [实验](textbook/experiments/index.md)：网页里的矩阵收缩实验，可以调维度和逐步看求和过程
- [术语表](textbook/glossary/index.md)、[习题](textbook/exercises/index.md)、[勘误](textbook/errata/index.md)
- [资料体系](textbook/sources/index.md)：OpenAI 论文家族、英文导论、社区读本和经典参考书的清单

## 本地运行

需要 Node.js 20+、pnpm、Python 3.11+。

```bash
pnpm install
pnpm dev          # 本地预览
pnpm build        # 构建站点
pnpm test         # Python 测试
pnpm test:ts      # 交互实验核心的测试（Node 24）
pnpm check        # 目录和章节结构检查
```

单独跑 Python 实验：

```bash
python experiments/python/tensor_basics.py
python experiments/python/tensor_contraction.py
```

Lean 部分在 `lean/` 目录，需要 elan：

```bash
cd lean
lake build
```

## 出处与许可

原创文字、图示和习题使用 CC BY 4.0（`LICENSE-CONTENT`）；代码、交互实验、Lean 文件和站点配置使用 MIT（`LICENSE`）。

英文导论、社区网站和日英交互教材的再发行许可还在逐个确认，所以仓库里没有放它们的 PDF 或大段原文，只保留链接和阅读笔记。第三方材料的引用和访问记录写在 [`NOTICE`](NOTICE) 和 [`sources/README.md`](sources/README.md)。

## 参与

想改错别字、补一个实验或者核对一段引用，都可以直接开 Issue 或 PR。具体流程见 [CONTRIBUTING.md](CONTRIBUTING.md)。现在最缺的是逐条核对论文版本和定理编号，以及把“证明骨架”补成真正能读懂的推导。

引用本仓库请参考 [CITATION.cff](CITATION.cff)。
