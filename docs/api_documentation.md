# API Documentation

This project integrates with the OpenWeatherMap API.

## Endpoint

https://api.openweathermap.org/data/2.5/weather

## Parameters

- q : City name
- appid : API key
- units : metric

Example Request:

https://api.openweathermap.org/data/2.5/weather?q=Hyderabad&appid=API_KEY&units=metric

## Response Fields Used

- main.temp
- main.humidity
- main.pressure
- wind.speed
- weather.description