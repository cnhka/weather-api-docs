import requests

url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": 'abc',
    "longitude": 104.06,
    "current_weather": True
}

try:
    resp = requests.get(url, params=params, timeout=10)

    print("请求 URL:", resp.url)
    print("状态码:", resp.status_code)
    print("Content-Type:", resp.headers.get("Content-Type"))
    print("响应体前300字符:", resp.text[:300])

    data = resp.json()

    if data.get("error"):
        print("API 返回错误：", data.get("reason"))
    else:
        cw = data["current_weather"]
        print(f"温度: {cw['temperature']}°C, 风速: {cw['windspeed']} km/h")

except requests.exceptions.ConnectTimeout:
    print("连接超时:TCP 握手没完成")
except requests.exceptions.SSLError:
    print("TLS 握手失败:证书或加密协商有问题")
except requests.exceptions.ConnectionError as e:
    print("连接错误:", e)
except Exception as e:
    print("其他错误:", e)



