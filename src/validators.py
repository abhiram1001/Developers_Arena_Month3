from src.database import get_connection


def validate_weather_data(data):
    issues = []

    if data["temperature"] < -100 or data["temperature"] > 60:
        issues.append("Temperature out of realistic range")

    if data["humidity"] < 0 or data["humidity"] > 100:
        issues.append("Humidity out of range")

    if data["pressure"] < 800 or data["pressure"] > 1100:
        issues.append("Pressure out of range")

    if data["wind_speed"] < 0:
        issues.append("Negative wind speed")

    return issues


def log_data_quality_issue(record_id, issue):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO data_quality_logs (record_id, issue_type, issue_description)
        VALUES (?, ?, ?)
    """, (record_id, "Validation Error", issue))

    conn.commit()
    conn.close()