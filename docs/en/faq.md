# FAQ


## 1. Does this project require an API key?

No. It uses the public Open-Meteo API, which does not require an API key.


## 2. Which Python version is required?

Python 3.11 or later is recommended.


## 3. How do I install dependencies?

Run `pip install requests`.


## 4. How do I run the script?

Run `python weather.py`.


## 5. Why does the API return an error?

Check that `latitude` and `longitude` are numbers, not strings.


## 6. Why is `current_weather` missing?

The API response may contain an error message. Print the full JSON to inspect it.


## 7. What do `temperature` and `windspeed` mean?

`temperature` is in °C and `windspeed` is in km/h.


## 8. Can I change the city?

Yes. Replace `latitude` and `longitude` with the target city's coordinates.


## 9. What if the request times out?

Check your network connection and increase the `timeout` value.


## 10. Where is the full documentation?

See the online documentation site linked in the README.
