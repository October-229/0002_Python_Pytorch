# Jupyter 使用说明

> 本文件汇总 **Jupyter Notebook** 运行相关的说明与常见问题，按「大类 → 条目」组织。
> 遇到新的运行问题就往对应大类里加一条。
>
> **注意**：本项目 notebook 的内核是 conda 环境 **`pytorch_view`**（`E:\Anaconda\envs\pytorch_view`，Python 3.14.7），不是项目里的 `.venv`。

---

## Jupyter 运行

### 1. 使用 d2l 的说明（重要）

《动手学深度学习》(d2l) 的笔记本运行时的版本问题，是最容易踩的坑。

#### 问题现象

运行旧版书（第 2 版）的笔记时，出现：

```
AttributeError: module 'd2l.torch' has no attribute 'train_ch3'
```

`evaluate_accuracy`、`set_figsize`、`use_svg_display` 等旧版函数也可能报同样的 `AttributeError`。
另外，`train_ch13` 等函数在无 GPU 时还会报 `IndexError: list index out of range`（见下）。

#### 原因

- 笔记代码是**旧版书（第 2 版）**的 API：`d2l.train_ch3`、`d2l.evaluate_accuracy`、`d2l.load_data_fashion_mnist` 等。
- 但 `d2l` 从 **1.0.0 起重写了整个 API**，改成 `d2l.Trainer`、`d2l.Module`、`d2l.FashionMNIST` 这套，旧的函数全部被删。
- 1.0.x 的 `try_all_gpus()` 在无 GPU 时返回空列表 `[]`，`train_ch13` 里 `devices[0]` 就报 `IndexError`。
- `pip install d2l`（不带版本号）永远装最新版 1.0.x，所以书和包对不上。

> 这不是代码写错，是**书的版本和安装的包版本不匹配**。

#### 一次性解决办法

把 `d2l` 降级回与旧书匹配的 **0.17.6**（注意用内核环境 `pytorch_view` 的 python）：

```powershell
E:\Anaconda\envs\pytorch_view\python.exe -m pip install d2l==0.17.6 --no-deps
```

- 必须加 `--no-deps`：`d2l 0.17.6` 硬性依赖 `numpy==1.21.5`（只支持 Python <3.11），本机是 Python 3.14，普通安装会失败。`--no-deps` 跳过旧依赖、只换 d2l 本体，现有的 numpy / matplotlib / pandas / jupyter 都不动。
- 降级后 `try_all_gpus()` 会返回 `[cpu]`，`train_ch13` 等函数就能在 CPU 上跑了。
- 装完后**重启 Jupyter 内核**再运行（否则内核内存里还是旧版 d2l，`import d2l` 拿到的是缓存，依然报错）。

#### 以后怎么避免（重要）

1. **不要**再执行 `pip install d2l` 或 `pip install --upgrade d2l` —— 会装回 1.0.3，所有旧笔记再次报错。
2. 万一要重装，固定用上面那条 `pytorch_view` + `d2l==0.17.6 --no-deps` 命令。
3. 建议在项目里放一个 `requirements.txt`，写明 `d2l==0.17.6`，以后统一按它装。

#### 本机环境速记

| 组件 | 版本 |
|---|---|
| 内核环境 | conda `pytorch_view`（`E:\Anaconda\envs\pytorch_view`） |
| Python | 3.14.7 |
| torch | 2.13.0 (CPU，无 GPU) |
| d2l | 0.17.6（已降级，勿升级） |
| numpy | 2.5.2 |

---

### 2. CPU 训练报 OMP 错误（libiomp5md.dll）

#### 问题现象

训练到一半报错退出：

```
OMP: Error #15: Initializing libiomp5md.dll, but found libiomp5md.dll already initialized.
```

这是 Anaconda + CPU 上很常见的 OpenMP 运行时冲突（torch 和 MKL 各带了一份）。

#### 解决办法

在 notebook 的**第一个单元格最前面**（必须在 `import torch` 之前）加：

```python
import os
os.environ['KMP_DUPLICATE_LIB_OK'] = 'TRUE'
```

（本项目 `B_Deep_Learn` 下的脚本已内置此修复，notebook 里需要自己加。）

---

