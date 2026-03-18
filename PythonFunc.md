# Python函数调用方式整理

在 Python 中，函数调用可以通过 **位置参数** 或 **关键字参数** 的方式传递参数。具体情况取决于函数的定义和调用方式：

## 1. 位置参数
- 参数的值是根据传递的顺序匹配到函数定义中的参数。
- 示例：

```python
def func(a, b, c):
    print(a, b, c)

func(1, 2, 3)  # 输出：1 2 3
```

## 2. 关键字参数
- 参数的值是通过明确的参数名传递的，与顺序无关。
- 示例：

```python
def func(a, b, c):
    print(a, b, c)

func(a=1, c=3, b=2)  # 输出：1 2 3
```

## 3. 混合使用
- 可以同时使用位置参数和关键字参数，但位置参数必须在关键字参数之前。
- 示例：

```python
def func(a, b, c):
    print(a, b, c)

func(1, c=3, b=2)  # 输出：1 2 3
```

## 4. `requests` 库的情况
- `requests` 的方法（如 `requests.post`）支持混合使用位置参数和关键字参数。
- 示例：

```python
import requests

url = "https://example.com"
headers = {"key": "value"}
body = {"data": "value"}

response = requests.post(url, headers=headers, json=body)
```

- 这里 `url` 是位置参数，`headers` 和 `json` 是关键字参数。

## 总结
在 Python 中，函数调用可以灵活选择位置参数或关键字参数，具体取决于函数定义和调用需求。像 `requests` 这样的库通常推荐使用关键字参数来提高代码的可读性和明确性。
