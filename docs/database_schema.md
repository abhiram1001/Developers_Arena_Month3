# Database Schema

The system uses SQLite as the primary database.

## Tables

### cities

Stores city metadata.

Columns:
- city_id (Primary Key)
- city_name
- country
- latitude
- longitude

---

### weather_records

Stores weather measurements.

Columns:
- record_id (Primary Key)
- city_id (Foreign Key)
- temperature
- humidity
- pressure
- wind_speed
- rainfall
- weather_description
- recorded_at

---

### daily_summary

Stores aggregated daily weather metrics.

Columns:
- summary_id
- city_id
- date
- avg_temp
- min_temp
- max_temp
- total_rainfall

---

### api_logs

Tracks API request information.

Columns:
- log_id
- request_time
- status_code
- response_time_ms
- error_message

---

### data_quality_logs

Stores validation issues detected in the ETL process.