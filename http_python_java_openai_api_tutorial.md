# HTTP协议、Python/Java通信与OpenAI兼容API调用教程

## 一、HTTP协议简介

HTTP（HyperText Transfer
Protocol）是互联网最基础的应用层协议，用于客户端和服务器之间的通信。

典型通信流程：

客户端 → HTTP Request → 服务器\
客户端 ← HTTP Response ← 服务器

协议层级：

应用层：HTTP\
传输层：TCP\
网络层：IP\
链路层：Ethernet / WiFi

默认端口：

  协议    端口
  ------- ------
  HTTP    80
  HTTPS   443

HTTPS = HTTP + TLS加密

------------------------------------------------------------------------

# 二、URL结构

URL结构：

protocol://host:port/path?query

示例：

https://api.openai.com/v1/chat/completions

分解：

  部分       含义
  ---------- ------------
  protocol   协议 https
  host       服务器地址
  port       端口
  path       资源路径
  query      查询参数

示例：

https://example.com/search?q=ai&page=2

------------------------------------------------------------------------

# 三、HTTP请求结构

HTTP Request结构：

请求行\
请求头\
空行\
请求体

示例：

POST /v1/chat/completions HTTP/1.1\
Host: api.openai.com\
Authorization: Bearer sk-xxxx\
Content-Type: application/json

{ "model":"gpt-4", "messages":\[{"role":"user","content":"hello"}\] }

## 请求行

结构：

Method Path Version

示例：

GET /index.html HTTP/1.1\
POST /login HTTP/1.1

## 请求头（Header）

常见Header：

  Header          用途
  --------------- --------------
  Host            服务器地址
  Authorization   认证Token
  Content-Type    数据类型
  User-Agent      客户端标识
  Accept          期望返回类型
  Cookie          会话信息

## 请求体（Body）

常见类型：

JSON

{ "name":"leo", "age":22 }

表单

username=leo&password=123

------------------------------------------------------------------------

# 四、HTTP响应结构

HTTP Response结构：

状态行\
响应头\
空行\
响应体

示例：

HTTP/1.1 200 OK\
Content-Type: application/json

{ "result":"hello world" }

## 常见状态码

  状态码   含义
  -------- ------------
  200      成功
  201      创建成功
  204      无返回
  301      永久重定向
  302      临时重定向
  400      请求错误
  401      未授权
  403      禁止访问
  404      未找到
  422      参数错误
  500      服务器错误

------------------------------------------------------------------------

# 五、HTTP方法

  方法     用途
  -------- ----------
  GET      获取资源
  POST     创建资源
  PUT      更新资源
  PATCH    部分更新
  DELETE   删除资源

示例：

GET /users\
POST /users\
GET /users/1\
PUT /users/1\
DELETE /users/1

------------------------------------------------------------------------

# 六、Python实现HTTP通信

安装库：

pip install requests

## GET请求

``` python
import requests

url = "https://httpbin.org/get"

params = {
    "name": "leo",
    "age": 22
}

response = requests.get(url, params=params)

print(response.url)
print(response.status_code)
print(response.text)
```

## POST JSON

``` python
import requests

url = "https://httpbin.org/post"

data = {
    "username": "leo",
    "password": "123"
}

response = requests.post(url, json=data)

print(response.json())
```

## 自定义Header

``` python
headers = {
    "User-Agent": "my-python-client",
    "Authorization": "Bearer token"
}

response = requests.get(url, headers=headers)
```

## 文件上传

``` python
files = {
    "file": open("test.txt", "rb")
}

response = requests.post(url, files=files)
```

------------------------------------------------------------------------

# 七、Java实现HTTP通信（OkHttp）

Maven依赖：

``` xml
<dependency>
  <groupId>com.squareup.okhttp3</groupId>
  <artifactId>okhttp</artifactId>
  <version>4.12.0</version>
</dependency>
```

## Java GET请求

``` java
OkHttpClient client = new OkHttpClient();

Request request = new Request.Builder()
        .url("https://httpbin.org/get")
        .build();

Response response = client.newCall(request).execute();

System.out.println(response.body().string());
```

## Java POST JSON

``` java
MediaType JSON = MediaType.parse("application/json");

String json = "{\"name\":\"leo\"}";

RequestBody body = RequestBody.create(json, JSON);

Request request = new Request.Builder()
        .url("https://httpbin.org/post")
        .post(body)
        .build();

Response response = client.newCall(request).execute();

System.out.println(response.body().string());
```

------------------------------------------------------------------------

# 八、Python调用OpenAI兼容API

OpenAI接口：

POST /v1/chat/completions

请求结构：

{ "model": "gpt-4", "messages": \[ {"role":"user","content":"hello"} \]
}

Python示例：

``` python
import requests

url = "https://api.openai.com/v1/chat/completions"

headers = {
 "Authorization": "Bearer sk-xxxx",
 "Content-Type": "application/json"
}

body = {
 "model": "gpt-4",
 "messages": [
  {"role": "user", "content": "你好"}
 ]
}

response = requests.post(url, headers=headers, json=body)

print(response.json())
```

获取回答：

``` python
print(response.json()["choices"][0]["message"]["content"])
```

------------------------------------------------------------------------

# 九、curl调试HTTP

GET请求：

curl https://httpbin.org/get

POST请求：

curl -X POST https://httpbin.org/post\
-H "Content-Type: application/json"\
-d '{"name":"leo"}'

OpenAI API示例：

curl https://api.openai.com/v1/chat/completions\
-H "Authorization: Bearer sk-xxx"\
-H "Content-Type: application/json"\
-d '{ "model":"gpt-4", "messages":\[{"role":"user","content":"hello"}\]
}'

------------------------------------------------------------------------

# 十、Python requests参数与HTTP映射

  requests参数   HTTP含义
  -------------- ---------------
  url            请求URL
  headers        请求头Header
  params         URL Query参数
  data           表单Body
  json           JSON Body
  files          文件上传Body
  cookies        Cookie

------------------------------------------------------------------------

# 十一、AI系统HTTP调用链

Agent\
↓\
HTTP Request\
↓\
AI API\
↓\
JSON Response\
↓\
Agent解析

例如：

OpenClaw\
↓\
HTTP\
↓\
DeepSeek API\
↓\
JSON\
↓\
Agent处理
