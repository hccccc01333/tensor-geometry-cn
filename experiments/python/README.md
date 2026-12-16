# Python 实验

当前脚本只使用 Python 标准库，不需要额外安装依赖。

| 脚本 | 作用 | 对应样章 |
| --- | --- | --- |
| `tensor_basics.py` | 乘积基、精确矩阵秩、简单矩阵判定、三指标共享标签切片 | 第一卷 第 1 章 |
| `tensor_contraction.py` | 确定性整数矩阵收缩、结果与运算次数 | 第一卷 第 2 章 |

## 运行

```bash
python experiments/python/tensor_basics.py
python experiments/python/tensor_contraction.py
python experiments/python/tensor_contraction.py 4 5 3
```

`tensor_contraction.py` 的默认输入与交互组件默认输入一致（$m=2,n=3,p=2$，seed 7）。

## 约定

- 矩阵元素、输出格式改动后，必须同步更新样章中引用的输出、交互组件与测试；
- 数学证明相关实验要注明“实验不是证明”；
- 后续引入 SymPy/SageMath 时：
  - 新增 `requirements-experiments.txt` 或说明依赖；
  - 在 CI 中安装依赖并运行；
  - 不把符号计算软件的输出直接当作形式化证明。
