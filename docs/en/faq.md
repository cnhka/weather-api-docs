# FAQ

## 1. Does this project require an API key?

No. The project uses the public Open-Meteo API, which does not require an API key.

## 2. Which Python version is required?

Python 3.11 or later is recommended. The project also runs on Python 3.14.

## 3. How do I install the dependency?

Run `pip install requests`.

## 4. How do I run the script?

Run `python weather.py` from the project root.

## 5. What city does the script query?

By default, it queries Chengdu using `latitude=30.67` and `longitude=104.06`.

## 6. How can I query a different city?

Replace the values of `latitude` and `longitude` in `params` with the target city's coordinates.

## 7. What does `current_weather` mean?

It is a request parameter and a response field that asks for current weather data.

## 8. Why does the script print `Content-Type`?

It helps verify that the server returned JSON rather than HTML or plain text.

## 9. What status codes does the API return?

Common codes include `200` for success, `400` for invalid parameters, and `404` for an incorrect URL path.

## 10. Why do I get `KeyError: 'current_weather'`?

The response may be an error JSON with `error: true` and `reason`, without a `current_weather` field. The script now checks `data.get("error")` before accessing `current_weather`.

## 11. What happens if `latitude` is set to `"abc"`?

The API returns `400` with `error: true` and a reason such as `Invalid value: Cannot initialize Float from invalid String value abc`.

## 12. What happens if the URL path is misspelled?

The API returns `404` with `{"reason":"Not Found","error":true}`.

## 13. What does `timeout=10` mean?

The request will wait at most 10 seconds before raising a timeout error.

## 14. How can I reproduce a request without Python?

Use `curl.exe -i` or open the full URL in a browser to inspect the status line, headers, and JSON body.

## 15. Where can I find troubleshooting and ticket examples?

See `troubleshooting.md`, the `tickets/` directory, and `escalation-template.md`.
