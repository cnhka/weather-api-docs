# 使用指南


## 环境要求

- 环境：Python 3.11+,需要requests库。
- 安装：pip install requests


## 运行方式

```powershell
python weather.py
```

以上命令会在终端输出当前天气


## 预期输出

温度：7.1℃，风速：7.3km/h


## 启动文档

mkdocs serve


## `weather.py`脚本运行流程图

```mermaid
flowchart TD
    A[开始] --> B[设置 url 和 params]
    B --> C[try: requests.get timeout=10]
    C --> D{请求异常?}
    D -- Timeout --> E[打印连接超时]
    D -- SSL --> F[打印 TLS 握手失败]
    D -- ConnectionError --> G[打印连接错误]
    D -- 否 --> H[打印请求 URL / 状态码 / Content-Type / 响应体前300字]
    H --> I[resp.json 转字典]
    I --> J{data.get error 为真?}
    J -- 是 --> K[打印 API 返回错误 reason]
    J -- 否 --> L[取 current_weather]
    L --> M[打印温度与风速]
    M --> N[结束]
    E --> N
    F --> N
    G --> N
    K --> N
```
