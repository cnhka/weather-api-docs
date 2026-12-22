# Weather API Docs

一个用Python调用Open-Meteo API并生成中文技术文档的示例项目

在线文档：https://cnhka.github.io/weather-api-docs/


## 项目状态

- 已完成：Python 调用 Open-Meteo API、JSON 解析、Markdown 文档、Git 管理、MkDocs 站点、GitHub Pages 部署
- 已完成：HTTP 诊断输出（状态码、Content-Type、响应体片段）
- 已完成：超时/SSL/连接错误处理
- 已完成：200 成功示例、400 参数错误、404 路径错误
- 已完成：FAQ、排障记录、工单示例、升级研发模板
- 已完成：使用 curl与Apifox复现请求、grep/tail 日志排查示例、连接排查顺序
- 已完成：模拟最小查询、新增项目全过程流程图与 `weather.py` 流程图


## 运行步骤

1. 安装Python 3.11+
2. 安装依赖：`pip install requests`
3. 运行脚本：

```bash
python hello.py
```


## 项目全过程流程图

```mermaid
flowchart LR
    A[编写 weather.py] --> B[运行脚本]
    B --> C[requests 发 GET 请求]
    C --> D{网络异常?}
    D -- 是 --> E[捕获 Timeout / SSL / ConnectionError]
    D -- 否 --> F[拿到 resp]
    F --> G[打印状态码 / Content-Type / 响应体]
    G --> H{是否 JSON?}
    H -- 否 --> I[打印原始文本]
    H -- 是 --> J[resp.json 转字典]
    J --> K{error: true?}
    K -- 是 --> L[打印 reason]
    K -- 否 --> M[取 current_weather 打印温度风速]
    M --> N[写入 docs/api.md 示例]
    N --> O[Git commit]
    O --> P[mkdocs gh-deploy]
    P --> Q[GitHub Pages 在线文档]
```

## 相关项目

- AI Text Evaluation:https://cnhka.github.io/ai-text-eval/
- Industry Documentation Samples:https://cnhka.github.io/industry-doc-samples/
