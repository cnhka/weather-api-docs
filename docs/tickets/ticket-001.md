# 工单 001：调用天气 API 返回空值


## 现象

客户反馈调用接口后，程序没有报错，但温度字段为空或显示 `None`。


## 环境与请求

- 脚本：`weather.py`
- 接口：`https://api.open-meteo.com/v1/forecast`
- 参数：`latitude`、`longitude`、`current_weather`


## 复现步骤

1. 运行 `python weather.py`
2. 查看终端输出
3. 对比 API 原始返回 JSON


## 排查过程

1. 检查请求 URL 与参数是否拼写正确.
2. 用浏览器或 `curl` 直接访问接口，确认是否返回数据.
3. 打印 `data.keys()`，确认返回结构。
4. 检查 `data["current_weather"]` 是否存在。
5. 检查字段名是否为 `temperature` / `windspeed`。


## 根因

客户把 `latitude` 传成了字符串，或请求参数名拼错，导致 API 返回错误信息而不是 `current_weather` 对象。


## 解决

- 将经纬度改为数字类型；
- 增加返回结构检查；
- 出错时打印完整 JSON 以便排查。


## 验证

重新运行 `python weather.py`，成功输出温度与风速
