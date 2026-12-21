# API说明


## 请求地址

`https://api.open-meteo.com/v1/forecast`


## 请求参数

|参数|类型|必填|说明|
|---|---|---|---|
|latitude|float|是|纬度，比如30.67|
|longitude|float|是|经度，比如104.06|
|current_weather|bool|是|是否返回当前天气|


## 返回字段

|字段|类型|说明|
|---|---|---|
|temperature|float|温度（℃）|
|windspeed|float|风速（km/h）|


## 成功示例

请求参数：`latitude=30.67`、`longitude=104.06`、`current_weather=True`

- 请求 URL：`https://api.open-meteo.com/v1/forecast?latitude=30.67&longitude=104.06&current_weather=True`
- 状态码：`200`
- Content-Type：`application/json; charset=utf-8`

响应体前 300 字符：

```json
{"latitude":30.685411,"longitude":104.00943,"generationtime_ms":0.2874135971069336,"utc_offset_seconds":0,"timezone":"GMT","timezone_abbreviation":"GMT","elevation":503.0,"current_weather_units":{"time":"iso8601","interval":"seconds","temperature":"°C","windspeed":"km/h","winddirection":"°","is_day":0}}
```

终端输出：

温度：7.1℃，风速7.3km/h


## 使用curl复现

```powershell
curl.exe -i "https://api.open-meteo.com/v1/forecast?latitude=30.67&longitude=104.06&current_weather=true"
```

返回状态行和响应头（节选）

```text
HTTP/1.1 200 OK
Date: Mon, 21 Dec 2026 07:49:59 GMT
Content-Type: application/json; charset=utf-8
```

响应体（节选）

```json
{
 "latitude":30.685411,
 "longitude":104.00943,
 "timezone":"GMT",
 "elevation":503.0
}
```

## 使用 Apifox 复现

1. 新建 HTTP 请求，Method 选 `GET`
2. URL 填 `https://api.open-meteo.com/v1/forecast`
3. Params 填 `latitude=30.67`、`longitude=104.06`、`current_weather=true`
4. 点击发送，查看状态码 `200`、响应头 `Content-Type: application/json` 和 JSON 响应体
5. 将 `latitude` 改为 `abc`，查看 `400` 与错误 JSON


## 验证方式

本页示例已通过以下方式复现：

- `weather.py`：打印状态码、Content-Type 与响应体片段
- `curl.exe -i`：命令行复现 200、400、404
- 浏览器直接访问完整 URL：查看原始 JSON
- Apifox / Postman也可用于图形化复现相同请求


## 错误示例


### 示例 1：路径拼写错误（404）

将 `forecast` 误写为 `forecas`：

- 请求 URL：`https://api.open-meteo.com/v1/forecas?latitude=30.67&longitude=104.06&current_weather=True`
- 状态码：`404`
- Content-Type：`application/json; charset=utf-8`
- 响应体：

```json
{"reason":"Not Found","error":true}
```

API 返回错误： Not Found


### 示例2：参数类型错误（400）

将 latitude 传入字符串 "abc"：

- 请求 URL：`https://api.open-meteo.com/v1/forecast?latitude=abc&longitude=104.06&current_weather=True`
- 状态码：400
- Content-Type：`application/json; charset=utf-8`
- 响应体：

```json
{"error":true,"reason":"Invalid value: Cannot initialize Float from invalid String value abc"}
```

API 返回错误： Invalid value: Cannot initialize Float from invalid String value abc


## 说明

这个API不需要API Key
