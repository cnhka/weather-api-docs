# Weather API DOCS

一个用Python调用Open-Meteo API并生成中文技术文档的示例项目。


## 项目说明

本项目演示Docs-as-Code最小闭环：调用公开API，解析JSON，编写Markdown文档，使用Git管理版本，并通过Mkdocs发布为在线文档站点。


## 文档结构

- [天气报告](weather.md)：成都当前天气示例
- [使用指南](usage.md)：环境与运行步骤
- [API说明](api.md)：请求参数、返回字段，成功示例、复现验证和错误示例
- [排障与工单](troubleshooting.md)：实际遇到的问题、日志排查、连接排查、模拟查询、修复方式与工单示例。
- [英文FAQ](en/faq.md):常见问题英文说明
- [变更记录](changelog.md)：版本更新记录


## 工单与升级模板

- [工单001-调用天气API返回空值](tickets/ticket-001.md)
- [工单002-KeyError'weather'](tickets/ticket-002.md)
- [工单003-latitude参数类型错误](tickets/ticket-003.md)
- [升级研发模板](escalation-template.md)


---

Copyright(c)2026 cnhka.Personal portfolio example. All rights reserved.
