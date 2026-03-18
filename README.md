# Python 学习笔记项目

本仓库用于个人学习 Python 过程中的代码示例与笔记整理，涵盖从基础语法到面向对象、模块与包、文件操作、异常处理以及部分科学计算 / 深度学习库（如 PyTorch）的使用示例。

## 目录结构

- `PythonFunc.md`：
  - 总结 Python 函数的调用方式（位置参数、关键字参数、混合调用），
  - 以 `requests.post` 为例说明实际库中参数使用方式。
- `http_python_java_openai_api_tutorial.md`：
  - 介绍 HTTP 协议基础、URL、请求/响应结构、常见方法和状态码；
  - 给出 Python `requests` 与 Java OkHttp 的 HTTP 调用示例；
  - 展示如何调用 OpenAI 兼容的 Chat Completion API，以及使用 `curl` 调试 HTTP 接口。
- `Python_LearningNote/`：Python 入门到进阶的 Jupyter Notebook 示例与简单模块/包。
  - `Basic.ipynb`：变量与数据类型、算术/比较/逻辑运算符。
  - `Control.ipynb`：条件语句、`for` / `while` 循环以及 `break` / `continue` / `pass`。
  - `Struction.ipynb`：列表、元组、字典、集合等常见数据结构及常用操作。
  - `Function.ipynb`：函数定义与调用，位置参数、默认参数、可变参数示例。
  - `ModuleAndPackage.ipynb`：
    - 标准库导入（`math`、`datetime` 等），
    - 第三方库导入（`numpy`、`pandas`、`matplotlib`），
    - 自定义模块 `mymodule` 与包 `my_package` 的导入与使用。
  - `Operate_docments.ipynb`：
    - 相对路径与绝对路径写法说明；
    - 文本文件的读写、覆盖与追加示例（`example1.txt`、`example2.txt`）。
  - `Exception_Handing.ipynb`：
    - 使用 `try / except / finally` 捕获异常；
    - 自定义异常类 `MyCustomError` 以及 `raise` 的用法。
  - `Object_Programing.ipynb`：
    - 面向对象示例：`Animal` 基类与 `Dog` / `Cat` 子类，
    - `BankAccount` 封装（私有属性 `__balance` 与访问方法）。
  - `TEST1.ipynb`、`TEST2.ipynb`：
    - 使用 PyTorch (`torch`) 创建张量、形状变换、随机张量和基本运算的练习。
  - `Catalog.ipynb`：整体学习路线/知识点目录说明。
  - `example1.txt`、`example2.txt`：文件操作相关的测试文本文件。
  - `mymodule.py`：简单自定义模块，包含 `greet()` 函数示例。
  - `my_package/`：示例包结构。
    - `__init__.py`：导出 `greet1`、`greet2`，演示 `__all__` 与包导入行为。
    - `module1.py`：定义 `greet1`、`greet2` 函数。

## 使用说明

### 环境要求

- Python 3.10 及以上（根据 Notebook 元数据，目前主要在 3.10 环境下编写）。
- 建议安装以下第三方库（部分 Notebook 中用到）：
  - `numpy`
  - `pandas`
  - `matplotlib`
  - `torch`（用于张量与深度学习入门示例）
  - `requests`（用于 HTTP / API 调用示例）

可以使用 `pip` 安装，例如：

```powershell
pip install numpy pandas matplotlib torch requests
```

### 打开与运行 Notebook

1. 使用 VS Code + Python / Jupyter 插件，或使用 JupyterLab / Jupyter Notebook 打开 `Python_LearningNote/` 下的 `.ipynb` 文件。
2. 逐个运行代码单元，可以根据输出理解每个语法点或概念。
3. 如需重置文件操作示例，请先运行 `Operate_docments.ipynb` 中“文件重置”的单元。

### 自定义模块与包示例

- 运行 `ModuleAndPackage.ipynb` 演示：
  - 如何将 `Python_LearningNote` 目录添加到 `sys.path`；
  - 如何导入 `mymodule` 并调用 `mymodule.greet()`；
  - 如何从 `my_package` 导入 `greet1`、`greet2` 并调用。

## 学习建议

- 建议按照 `Catalog.ipynb` 中的顺序学习：
  1. 基础语法与数据类型（`Basic.ipynb`）
  2. 控制结构与数据结构（`Control.ipynb`、`Struction.ipynb`）
  3. 函数与模块/包（`Function.ipynb`、`ModuleAndPackage.ipynb`、`PythonFunc.md`）
  4. 文件操作与异常处理（`Operate_docments.ipynb`、`Exception_Handing.ipynb`）
  5. 面向对象编程（`Object_Programing.ipynb`）
  6. 进阶与实践：HTTP / API 调用、PyTorch 张量操作等（`http_python_java_openai_api_tutorial.md`、`TEST1.ipynb`、`TEST2.ipynb`）。

你可以在此基础上继续补充更多 Notebook 或脚本，将它作为个人 Python 学习与实验的长期仓库。
