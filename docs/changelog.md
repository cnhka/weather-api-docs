# 变更记录

## 0.1.0

- 初始化项目
- 添加天气 API 调用脚本
- 配置 MkDocs 文档站点
- 补充排障记录和导航


## 0.2.0

- 完善 Python 调用 Open-Meteo API 与 JSON 解析
- 为 `weather.py` 增加 HTTP 诊断输出（URL、状态码、Content-Type、响应体片段）
- 增加超时、SSL、连接错误处理<br/>- 验证并记录 200 成功示例、400 参数错误、404 路径错误
- 新增 curl 与Apifox复现、`grep`/`tail` 日志排查示例及连接排查顺序
- 新增 FAQ、排障记录、工单示例与升级研发模板
- 更新 README，补充在线文档链接与项目状态
