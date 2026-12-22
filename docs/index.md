# Weather API DOCS

一个用Python调用Open-Meteo API并生成中文技术文档的示例项目。


## 项目说明

本项目演示Docs-as-Code最小闭环：调用公开API，解析JSON，编写Markdown文档，使用Git管理版本，并通过Mkdocs发布为在线文档站点。


## 文档结构

- [天气报告](weather.md)：成都当前天气示例
- [使用指南](usage.md)：环境、运行步骤与`weather.py`脚本运行流程图
- [API说明](api.md)：请求参数、返回字段、成功示例、复现验证和错误示例
- [排障记录](troubleshooting.md)：实际遇到的问题、日志排查、连接排查、模拟查询、修复方式
- [工单与升级](tickets.md):调用天气API返回空值、KeyError、latitude参数类型错误、升级研发模板
- [英文FAQ](en/faq.md):常见问题英文说明
- [变更记录](changelog.md)：版本更新记录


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

---

Copyright(c)2026 cnhka.Personal portfolio example. All rights reserved.
