# 工单 002：KeyError: 'weather' / 'current_weather'

## 现象

运行 `python weather.py` 时报错：

- `KeyError: 'weather'`：代码把字段名写成了 `weather`
- `KeyError: 'current_weather'`：API 未返回正常天气对象，`data` 中没有 `current_weather`

## 复现

1. 将 `data["current_weather"]` 改为 `data["weather"]`，运行 `python weather.py`，出现 `KeyError: 'weather'`。
2. 将 `latitude` 改为 `"abc"` 后运行，API 返回错误 JSON，脚本在取 `data["current_weather"]` 时出现 `KeyError: 'current_weather'`。

## 排查

1. 打印 `resp.status_code` 和 `resp.text`，确认 API 实际返回。
2. 检查 `data.get("error")`：若为真，打印 `reason`，按原因修正参数。
3. 核对字段名：正常响应中是 `current_weather`，不是 `weather`。
4. 确认 `data` 中存在 `current_weather` 后再取值。

## 根因

- `KeyError: 'weather'`：字段名拼写错误。
- `KeyError: 'current_weather'`：参数错误/路径错误导致 API 返回错误 JSON，其中不含 `current_weather`。

## 解决

- 将 `data["weather"]` 改回 `data["current_weather"]`。
- 将 `latitude` 改回数字 `30.67`，并确认 URL 为 `/v1/forecast`。

## 验证

重新运行 `python weather.py`，成功输出温度与风速。

