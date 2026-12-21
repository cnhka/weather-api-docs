# 排障记录

记录本项目搭建过程中遇到的实际问题和修复方式


## 1.Markdown 标题与段落格式

- **现象**：标题没有被渲染成大字号，列表和代码块粘在一起。
- **原因**：`#`、`-`、`1.`后面缺少空格；段落之间缺少空行；代码块闭合反引号缺失或写成了单引号。
- **修复**：
  - `#`和标题文字之间加一个空格(`# 标题`)
  - `-`、`1.`后面加一个空格
  - 不同段落，列表，代码块之间空一行。
  - 代码块前后都要用三个反引号```` ``` ````闭合
  - 文件末尾保留一个换行


## 2.Python字符串引号位置错误

- **现象**：运行`python weather.py`时报错：`SyntaxError:invaid character'℃'。
- **原因**：字符串双引号位置错误，符号落到字符串外，Python把它当成非法字符。
- **修复**：统一英文半角引号，把`℃`放回字符串内部；确认末尾的`"`和`）`闭合。
- **验证**：重新运行`python weather.py`，输出：温度7.1℃，风速7.3km/h。


## 3.YAML冒号后缺少空格

- **现象**：Mkdocs导航不生效，站点左侧没有"首页/天气报告"。
- **原因**：`mkdocs.yml`中写成`- 首页：index.md`，冒号后没有空格，YAML将其识别为普通字符串。
- **修复**：改为`- 首页： index.md`、`- 天气报告： weather.md`，冒号后保留一个空格。
- **验证**：刷新`http://127.0.0.1:8000/`，左侧导航正常显示。


## 日志排查示例

**输入**

```text
grep "ERROR" app.log
```


**输出**

```text
2026-12-21 09:00:02 ERROR request timeout
```

**输入**

```text
tail -n 3 app.log
```

**输出**

```text
2026-12-21 09:00:02 ERROR request timeout
2026-12-21 09:00:03 INFO retry
2026-12-21 09:00:04 INFO success temperature=6.9
```


## 连接排查顺序

1. DNS：`nslookup api.open-meteo.com`
2. TCP：`ping api.open-meteo.com` 或 `curl -v` 看到 `Connected to`
3. TLS：`curl -v` 看到 `TLS handshake` / `SSL certificate`
4. HTTP：看到 `HTTP/1.1 200 OK` 和 JSON 响应体


 示例：GitHub push 出现 `SSL/TLS connection failed`，属于第 3 层 TLS 握手失败，不是 Python 代码错误。


## 模拟查询示例

```sql
SELECT id,status,created_at From tickets WHERE status = 'open' ORDER BY created_at DESC LIMIT 5
```


## 相关工单

- [工单 001](tickets/ticket-001.md)
- [工单 002](tickets/ticket-002.md)
- [工单 003](tickets/ticket-003.md)


## 升级研发模板

- [升级模板](escalation-template.md)
