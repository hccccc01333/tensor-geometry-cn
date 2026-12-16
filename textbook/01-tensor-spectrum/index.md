---
title: 第一卷 · 张量与渐近谱
volume: 1
status: drafting
---

# 第一卷 · 张量与渐近谱

**Tensors and the Asymptotic Spectrum**

> [!INFO] 本卷状态
> 共 8 章。第 1–2 章为样章（status: sample），第 3–8 章为初稿（status: draft）；全部章节仍需按来源逐条审校。

## 本卷要解决的问题

后五卷反复使用三个动作：

1. 把多站点对象写成张量，只允许**站点各自**做线性变换；
2. 在“允许张量积”和“允许叠加/直和”两种结构下，定义稳定的测量；
3. 把精确的整数不变量换成一个**渐近**不变量，以便它在小误差下仍然可靠。

第一卷把这三件事所需的工具补齐。它不直接进入数论，而是先建立统一语言：

- 张量、简单张量与张量秩；
- 张量积、局部映射与张量网络；
- 限制、退化、直和与直积；
- 半环、预序与 Strassen 渐近谱；
- 谱泛函与渐近复杂度。

## 章节地图

| 章 | 标题 | 状态 | 本卷中的任务 |
| ---: | --- | --- | --- |
| 1 | [张量是什么](/01-tensor-spectrum/01-what-is-a-tensor) | **样章** | 多重线性定义、坐标、简单张量与张量秩 |
| 2 | [张量积与张量收缩](/01-tensor-spectrum/02-tensor-product-contraction) | **样章** | 泛性质、坐标收缩、矩阵乘法与张量网络；含交互实验 |
| 3 | [张量秩与边界秩](/01-tensor-spectrum/03-rank-and-border-rank) | 初稿 | 从精确秩过渡到边界秩与通用性 |
| 4 | [张量限制与退化](/01-tensor-spectrum/04-restriction-and-degeneration) | 初稿 | 局部映射、$\preceq$ 与退化 |
| 5 | [张量的直和与直积](/01-tensor-spectrum/05-direct-sum-and-product) | 初稿 | 两种运算与次可加性 |
| 6 | [半环与预序结构](/01-tensor-spectrum/06-semirings-and-preorders) | 初稿 | 渐近谱的代数语言 |
| 7 | [Strassen 渐近谱](/01-tensor-spectrum/07-strassen-asymptotic-spectrum) | 初稿 | 谱点、渐近限制与渐近谱 |
| 8 | [谱泛函与渐近复杂度](/01-tensor-spectrum/08-spectral-functionals-and-complexity) | 初稿 | 谱泛函、复杂度的谱上界与几何化动机 |

## 学习目标

读完本卷，你应该能够：

- 在给定基下写出张量坐标，并判断一个张量是否为简单张量；
- 用泛性质说明张量积的存在与唯一性，并把矩阵乘法、张量收缩写成指标公式；
- 解释为什么局部线性映射不能增加割秩、为什么张量积把秩乘起来；
- 区分精确秩、边界秩与渐近秩；
- 叙述渐近谱的四个公理，并理解 $\preceq$、直和与张量积的相互作用。

## 主要来源

| 来源 | 用途 | 核对状态 |
| --- | --- | --- |
| [Strassen, *The asymptotic spectrum of tensors* (1988)](https://doi.org/10.1515/crll.1988.384.102) | 渐近谱、渐近限制、支撑泛函 | 待精读 |
| [Arithmetic Tensor Geometry Done Right](https://perelmanai.github.io/atg/book.pdf), Ch. 1–2, 5 | 张量、局部映射、割秩与谱点的教学顺序 | 已用于样章对照（2026-12-15 版） |
| Landsberg, *Tensors: Geometry and Applications*；Kolda & Bader | 张量代数与分解背景 | 待核版本与页码 |
| [OpenAI math Family 379](https://github.com/openai/math/blob/main/lean/docs/379.md) | 新理论中使用的张量语言 | 待核对章节与定理号 |

## 完成标准

- 每章八个模块齐全，定义、命题与证明可逐行核对；
- 每个新概念至少有一个计算例和一个非例；
- 交互实验与 Python 代码符号一致、输出可复现；
- 需要形式化的命题有可编译的 Lean 文件，并写明覆盖范围；
- 章末对照表列出原始来源、定理编号与核对状态。
