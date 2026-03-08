# ETL Workflow

The ETL pipeline performs automated weather data processing.

## Extract

Weather data is retrieved using the OpenWeatherMap API.

API Client:
src/api_client.py

## Transform

Raw JSON data is converted into structured format including:

- city
- temperature
- humidity
- pressure
- wind speed
- rainfall
- weather description

Transformation occurs in:

src/etl_pipeline.py

## Load

Processed data is inserted into SQLite tables:

- cities
- weather_records

## Validation

Data validation ensures realistic weather values:

- Temperature range
- Humidity range
- Pressure limits

Validation logic:

src/validators.py