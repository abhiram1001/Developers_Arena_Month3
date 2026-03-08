# Deployment Guide

## 1 Install Dependencies

pip install -r requirements.txt

## 2 Configure Environment Variables

Create .env file:

OPENWEATHER_API_KEY=your_api_key

## 3 Initialize Database

python -m scripts.run_pipeline

## 4 Run ETL Pipeline

python -m scripts.run_pipeline

## 5 Start Scheduler

python -m scripts.run_scheduler

## 6 Generate Reports

python -m scripts.generate_report