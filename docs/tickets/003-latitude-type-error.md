# 工单 003：latitude 参数类型错误


## 现象

将 `latitude` 设为 `"abc"` 后运行，脚本报 `KeyError: 'current_weather'`。


## 复现

修改 `params` 中 `"latitude": "abc"`，运行 `python weather.py`。


## 排查

打印 API 返回内容，出现 `error: true` 和 `reason`，说明 API 返回错误而非天气数据。


## 根因

API 要求 latitude 为数字且在合法范围内，传入字符串导致请求失败。


## 解决

将 `latitude` 改回 `30.67`。


## 验证

重新运行，正常输出天气。
