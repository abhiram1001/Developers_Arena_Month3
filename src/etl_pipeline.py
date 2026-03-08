from src.api_client import fetch_weather
from src.database import get_connection
from src.validators import validate_weather_data, log_data_quality_issue


def extract_weather(city_name):
    return fetch_weather(city_name)


def transform_weather(raw_data):
    if not raw_data:
        return None

    try:
        transformed = {
            "city": raw_data["name"],
            "country": raw_data["sys"]["country"],
            "temperature": raw_data["main"]["temp"],
            "humidity": raw_data["main"]["humidity"],
            "pressure": raw_data["main"]["pressure"],
            "wind_speed": raw_data["wind"]["speed"],
            "rainfall": raw_data.get("rain", {}).get("1h", 0),
            "description": raw_data["weather"][0]["description"]
        }

        return transformed

    except KeyError:
        return None


def load_weather(data):
    conn = get_connection()
    cursor = conn.cursor()

    # Insert city if not exists
    cursor.execute("""
        INSERT OR IGNORE INTO cities (city_name, country)
        VALUES (?, ?)
    """, (data["city"], data["country"]))

    # Get city_id
    cursor.execute("""
        SELECT city_id FROM cities
        WHERE city_name = ? AND country = ?
    """, (data["city"], data["country"]))

    city_id = cursor.fetchone()[0]

    # Insert weather record
    cursor.execute("""
        INSERT INTO weather_records (
            city_id, temperature, humidity,
            pressure, wind_speed, rainfall,
            weather_description
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        city_id,
        data["temperature"],
        data["humidity"],
        data["pressure"],
        data["wind_speed"],
        data["rainfall"],
        data["description"]
    ))

    # Get inserted record ID
    record_id = cursor.lastrowid

    conn.commit()
    conn.close()

    # 🔎 Run Validation After Insert
    issues = validate_weather_data(data)

    for issue in issues:
        log_data_quality_issue(record_id, issue)


def run_pipeline(city_name):
    raw_data = extract_weather(city_name)
    transformed_data = transform_weather(raw_data)

    if transformed_data:
        load_weather(transformed_data)
        print("ETL Pipeline executed successfully.")
    else:
        print("ETL failed.")