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

终端输出：

温度：7.1℃，风速7.3km/h


## 错误示例

如果参数写错，接口会返回错误信息，例如：

error:true

reason:invalid latitude


## 说明

这个API不需要API Key
