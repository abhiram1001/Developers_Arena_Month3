# System Architecture

The Weather Data Pipeline System is designed as a modular data engineering application that automates the process of collecting, transforming, storing, and analyzing weather data.

## Architecture Components

1. API Layer
   - Fetches real-time weather data from OpenWeatherMap API.

2. ETL Pipeline
   - Extracts weather data from the API
   - Transforms JSON responses into structured records
   - Loads processed data into SQLite database

3. Database Layer
   - Stores normalized weather data
   - Maintains city records and weather measurements
   - Tracks API logs and data quality logs

4. Automation Layer
   - Scheduler triggers automated pipeline execution

5. Monitoring Layer
   - Tracks system health
   - Provides insights into pipeline performance

6. Reporting Layer
   - Generates analytical reports in CSV format.

## Data Flow

API → ETL Pipeline → Validation → Database → Analytics → Reports