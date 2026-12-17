# Lean 4 形式化

本目录只存放**经过编译器检查**的 Lean 4 代码，并明确标注覆盖范围。

## 当前内容

| 文件 | 内容 | 对应章节 | 范围 |
| --- | --- | --- | --- |
| `TensorGeometry/Basic.lean` | 共享标签张量的**坐标数组模型** `SharedLabelArray`，以及 `sharedLabel` 在固定标准基下的定义、对角取 1、非对角取 0 | 第一卷 第 1 章 | 仅为最小坐标模型；**不是**抽象多重线性映射、张量积、基变换、张量秩或预印本定理的形式化 |
| `TensorGeometry.lean` | 库入口，导入 `TensorGeometry.Basic` | — | — |

## 版本

`lean-toolchain` 固定为 `leanprover/lean4:v4.37.0`。本项目当前不依赖 Mathlib；
若后续加入依赖，必须更新 `lakefile.toml`、`lake-manifest.json` 与本节说明。

## 构建

安装 [elan](https://github.com/leanprover/elan) 后，在本目录运行：

```bash
lake build
```

CI 使用 `leanprover/lean-action@v1` 编译本目录。若 CI 未通过，相应代码不得在教材中标为“已验证”。

## 写作规则

1. 每个 Lean 文件在读之前先看它**证明了什么、没有证明什么**；
2. 不把“原论文有 Lean 文档”写成“原论文的每条陈述都已经完整形式化”；
3. 教材中展示的代码片段必须来自本目录可编译文件（或明确标注为伪代码/示意）；
4. 新形式化需要注明对应的论文、定理号、版本，以及在原论文中的准确陈述。

## 为什么目前只放这么少

这是初稿与样章阶段的刻意选择：与其展示无法编译或夸大覆盖的 Lean 代码，不如先建立可靠的编译与审查流程。
矩阵收缩、双误差与几何下界的形式化需要引入 Mathlib 并逐句核对原论文，已列在仓库 Roadmap 中。
