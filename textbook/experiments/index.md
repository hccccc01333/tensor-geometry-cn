---
title: 实验总览
description: 张量几何中文教材的交互实验、Python 实验与 Lean 形式化入口。
---

# 实验总览

本教材的“可执行”分成三层，彼此不替代：

1. **网页交互实验**：在浏览器中探索定义与运算，帮助建立直觉；
2. **Python 实验**：用可复现脚本检验计算，并配有单元测试；
3. **Lean 4 形式化**：只对经过编译器检查的有限命题作形式化验证。

> [!WARNING]
> 数值实验与交互实验**不是证明**。它们能帮助发现错误、建立直觉，但每个一般结论仍必须回到严格数学证明。

## 交互实验：二阶张量收缩

<TensorContractionLab />

### 这个实验对应什么

对应[第一卷 第 2 章](/01-tensor-spectrum/02-tensor-product-contraction)中的矩阵乘法：

$$
 C_{ij}=\sum_{k=1}^{n}A_{ik}B_{kj},
 \qquad
 A\in K^{m\times n},\quad B\in K^{n\times p}.
$$

实验允许：

- 调整外部指标 $i$、共享指标 $k$、外部指标 $j$ 的大小（1 到 6）；
- 生成确定性的整数矩阵并重新随机；
- 逐步固定 $k$，观察当前切片对结果矩阵的贡献；
- 实时查看结果形状、标量乘法次数与加法次数。

交互组件的源码在 `experiments/interactive/TensorContractionLab.vue`，纯计算核心在 `experiments/interactive/tensorContraction.ts`。

## Python 实验

实验代码位于 `experiments/python/`，目前不依赖第三方库：

| 脚本 | 内容 | 对应章节 |
| --- | --- | --- |
| `tensor_basics.py` | 乘积基、矩阵秩、简单矩阵判定、$2\times2\times2$ 共享张量切片 | 第 1 章 |
| `tensor_contraction.py` | 矩阵收缩、确定性输入、运算次数统计 | 第 2 章 |

运行方式：

```bash
python experiments/python/tensor_basics.py
python experiments/python/tensor_contraction.py
python experiments/python/tensor_contraction.py 4 5 3
```

测试：

```bash
python -m unittest discover -s tests -v
```

两个脚本与网页交互组件使用同一套确定性伪随机输入约定；这是为了让正文中列出的矩阵与运算次数可以逐字复现。

## Lean 4 形式化

目前只收录了[第 1 章](/01-tensor-spectrum/01-what-is-a-tensor)的最小示例：共享标签张量的定义、对角取值为 1、非对角取值为 0。编译与覆盖范围见 `lean/README.md`。

后续章节的 Lean 代码会遵守三条规则：

1. 必须由 CI 编译；
2. 必须写明 Lean/Mathlib 版本与覆盖的命题；
3. 不把“存在一个已编译的引理”写成“整章/整篇论文已形式化”。

## 计划中的实验

| 实验 | 目标章节 | 计划内容 | 状态 |
| --- | --- | --- | --- |
| 共享指标的可拖动三角形 | 第二卷 第 3–4 章 | 拖动站点，显示 $\Delta$、半周长与绕路增益 | 规划中 |
| 双误差与分母占比 | 第三卷 第 4–5 章 | 调整 $b,q,\varepsilon$，观察下界何时失效 | 规划中 |
| 乘积公式 | 第四卷 第 2 章 | 显示有理数在各素数处与实处的绝对值分解 | 规划中 |
| 切片秩的两线打包 | 第三卷 第 8 章 | 展示三种切片方向的打包界 | 规划中 |
