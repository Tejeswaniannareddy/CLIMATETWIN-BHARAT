# ClimateTwin-Bharat API Documentation

## Base URL

http://localhost:5000/api

---

## Flood Prediction

POST /predict/flood

Request:

{
  "rainfall": 120,
  "river_level": 8,
  "soil_moisture": 70
}

Response:

{
  "risk": "High"
}

---

## Drought Prediction

POST /predict/drought

Request:

{
  "temperature": 40,
  "rainfall": 5,
  "humidity": 30
}

Response:

{
  "risk": "High"
}

---

## Heatwave Prediction

POST /predict/heatwave

Request:

{
  "temperature": 44,
  "humidity": 25,
  "wind_speed": 8
}

Response:

{
  "risk": "High"
}

---

## AQI Prediction

POST /predict/aqi

Request:

{
  "pm25": 90,
  "pm10": 150,
  "no2": 40,
  "so2": 10
}

Response:

{
  "aqi": 185
}