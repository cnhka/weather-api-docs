# 工单 002：KeyError 'weather'


## 现象

运行 `python weather.py` 报错：`KeyError: 'weather'`


## 复现

将 `data["current_weather"]` 改为 `data["weather"]`，运行脚本。


## 排查

检查 API 返回 JSON，确认字段名为 `current_weather`，不存在 `weather`。


## 根因

字段名拼写错误。


## 解决

改回 `data["current_weather"]`。


## 验证

重新运行，正常输出温度与风速。
