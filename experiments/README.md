# 实验（experiments/）

本目录包含两类可执行材料：

| 目录 | 内容 | 运行环境 |
| --- | --- | --- |
| [`interactive/`](interactive/README.md) | Vue 3 + TypeScript 交互组件，被 VitePress 站点嵌入 | Node.js / pnpm / VitePress |
| [`python/`](python/README.md) | 纯标准库 Python 实验与 CLI | Python ≥ 3.11 |

## 设计原则

1. 交互实验必须对应一个明确的数学定义或定理，而不是装饰；
2. 前端与 Python 版本尽量共享可复现的输入约定，方便读者对照；
3. 所有一般性数学结论仍以证明为准；实验只用于探索和验证计算；
4. 不调用大模型 API、不需要后端、不需要数据库；
5. 新增实验要同时在 `textbook/experiments/index.md` 登记，并补测试。

## 现有实验

- 交互实验：二阶张量收缩（矩阵乘法），对应[第一卷 第 2 章](../textbook/01-tensor-spectrum/02-tensor-product-contraction.md)。
- Python：`tensor_basics.py`（第 1 章）、`tensor_contraction.py`（第 2 章）。

## 测试

```bash
python -m unittest discover -s tests -v
```

测试文件位于仓库根目录 `tests/`。
