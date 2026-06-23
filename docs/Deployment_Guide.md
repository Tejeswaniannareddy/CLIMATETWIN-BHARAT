# Deployment Guide

## Clone Repository

git clone https://github.com/your-repo/ClimateTwin-Bharat.git

## Backend Setup

cd backend

pip install -r requirements.txt

python app.py

Server runs on:

http://localhost:5000

## Frontend Setup

cd frontend

npm install

npm start

Frontend runs on:

http://localhost:3000

## Build Production

npm run build

## Run ML Models

Open notebooks folder and execute:

EDA.ipynb
Flood_Model.ipynb
Drought_Model.ipynb
Heatwave_Model.ipynb
AQI_Model.ipynb