# ClimateTwin-Bharat

## Overview

ClimateTwin-Bharat is an AI-powered Climate Digital Twin platform for India developed for the Bharatiya Antariksha Hackathon. The system integrates climate, rainfall, air quality, and satellite datasets to simulate environmental conditions and predict climate-related risks.

The platform predicts:

- Flood Risk
- Drought Risk
- Heatwave Risk
- Air Quality Risk (AQI)

It provides:

- Interactive GIS Dashboard
- Climate Digital Twin Engine
- AI Prediction Services
- Climate Risk Scoring
- Leaflet-Based India Visualization
- PDF Report Generation
- AI Climate Chatbot
- REST APIs
- Machine Learning Training Pipelines

---

# Architecture

## Frontend

- React
- Vite
- React Router
- Axios
- Recharts
- Leaflet

## Backend

- FastAPI
- SQLAlchemy
- Pandas
- NumPy
- Scikit-Learn
- Joblib

## Machine Learning

- Random Forest
- Gradient Boosting
- XGBoost (Optional)

## Reporting

- ReportLab

## Deployment

- Docker
- Docker Compose

---

# Project Structure

```text
ClimateTwin-Bharat/
├── backend/
├── frontend/
├── data/
├── notebooks/
├── docs/
├── requirements.txt
├── docker-compose.yml
└── README.md
```

---

# Core Modules

## Climate Twin Engine

Generates a digital representation of environmental conditions using:

- Rainfall
- Temperature
- Humidity
- AQI
- Satellite-derived indicators

---

## Prediction Models

### Flood Prediction

Inputs:

- Rainfall
- River Level
- Humidity
- Soil Moisture

Output:

- Flood Risk Score

---

### Drought Prediction

Inputs:

- Rainfall
- Temperature
- Soil Moisture

Output:

- Drought Risk Score

---

### Heatwave Prediction

Inputs:

- Temperature
- Humidity
- Wind Speed

Output:

- Heatwave Risk Score

---

### AQI Prediction

Inputs:

- PM2.5
- PM10
- NO2
- SO2
- CO

Output:

- AQI Category
- AQI Risk Score

---

# API Endpoints

## Climate Overview

```http
GET /api/climate/overview
```

---

## Flood Prediction

```http
POST /api/flood/predict
```

---

## Drought Prediction

```http
POST /api/drought/predict
```

---

## Heatwave Prediction

```http
POST /api/heatwave/predict
```

---

## AQI Prediction

```http
POST /api/aqi/predict
```

---

## Report Generation

```http
POST /api/report/generate
```

---

## Climate Assistant

```http
POST /api/chatbot/query
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/example/ClimateTwin-Bharat.git
cd ClimateTwin-Bharat
```

---

## Backend Setup

```bash
python -m venv venv

source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run backend:

```bash
uvicorn backend.app:app --reload
```

---

## Frontend Setup

```bash
cd frontend

npm install

npm run dev
```

---

# Docker Deployment

Build:

```bash
docker-compose build
```

Run:

```bash
docker-compose up
```

Application:

```text
Frontend:
http://localhost:5173

Backend:
http://localhost:8000

Swagger:
http://localhost:8000/docs
```

---

# Machine Learning Workflow

1. Load raw datasets
2. Clean data
3. Engineer features
4. Train models
5. Evaluate performance
6. Save trained models
7. Serve predictions through APIs

---

# Risk Score Categories

| Score | Category |
|---------|----------|
| 0-25 | Low |
| 26-50 | Moderate |
| 51-75 | High |
| 76-100 | Severe |

---

# Dashboard Features

- India GIS Map
- Climate Indicators
- Flood Layer
- Drought Layer
- Heatwave Layer
- AQI Layer
- Charts & Trends
- Report Downloads
- Chatbot Interface

---

# Data Sources

Supported sources:

- IMD
- CPCB
- ISRO Satellite Data
- OpenWeather APIs
- State Disaster Management Datasets

---

# Testing

Run backend tests:

```bash
pytest backend/tests
```

---

# License

MIT License

---

# Hackathon Theme

AI-Powered Climate Digital Twin for India leveraging geospatial intelligence, climate analytics, machine learning, and satellite-derived environmental monitoring.
