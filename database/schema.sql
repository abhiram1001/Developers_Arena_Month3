CREATE TABLE IF NOT EXISTS cities (
    city_id INTEGER PRIMARY KEY AUTOINCREMENT,
    city_name TEXT NOT NULL,
    country TEXT NOT NULL,
    latitude REAL,
    longitude REAL,
    UNIQUE(city_name, country)
);

CREATE TABLE IF NOT EXISTS weather_records (
    record_id INTEGER PRIMARY KEY AUTOINCREMENT,
    city_id INTEGER NOT NULL,
    temperature REAL NOT NULL,
    humidity INTEGER,
    pressure INTEGER,
    wind_speed REAL,
    rainfall REAL,
    weather_description TEXT,
    recorded_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (city_id) REFERENCES cities(city_id)
);

CREATE TABLE IF NOT EXISTS daily_summary (
    summary_id INTEGER PRIMARY KEY AUTOINCREMENT,
    city_id INTEGER NOT NULL,
    date DATE NOT NULL,
    avg_temp REAL,
    min_temp REAL,
    max_temp REAL,
    total_rainfall REAL,
    FOREIGN KEY (city_id) REFERENCES cities(city_id)
);

CREATE TABLE IF NOT EXISTS api_logs (
    log_id INTEGER PRIMARY KEY AUTOINCREMENT,
    request_time DATETIME DEFAULT CURRENT_TIMESTAMP,
    status_code INTEGER,
    response_time_ms INTEGER,
    error_message TEXT
);

CREATE TABLE IF NOT EXISTS data_quality_logs (
    dq_id INTEGER PRIMARY KEY AUTOINCREMENT,
    record_id INTEGER,
    issue_type TEXT,
    issue_description TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (record_id) REFERENCES weather_records(record_id)
);