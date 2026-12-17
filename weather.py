import requests

url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": 30.67,
    "longitude":104.06,
    "current_weather":True
}

rsp = requests.get(url,params=params,timeout=10)
data = rsp.json()
cw = data["current_weather"]
print(f"温度：{cw['temperature']}℃，风速：{cw['windspeed']}km/h")
