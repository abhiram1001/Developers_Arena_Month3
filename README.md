# Weather Data Pipeline System

## Overview

This project implements a complete weather data pipeline that collects real-time weather data from the OpenWeatherMap API, processes it using an ETL pipeline, stores it in a SQLite database, and generates analytical reports.

## Features

- API Integration
- Automated ETL Pipeline
- Data Validation
- SQLite Database Storage
- Automated Scheduler
- System Monitoring
- Analytical Report Generation

## Project Structure

config – configuration files  
data – datasets  
database – SQLite database and schema  
docs – technical documentation  
logs – system logs  
scripts – pipeline execution scripts  
src – source code modules  
tests – test cases  

## Run Pipeline

python -m scripts.run_pipeline

## Generate Reports

python -m scripts.generate_report