import csv
from src.database import get_connection


def generate_temperature_report():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT c.city_name,
               AVG(w.temperature),
               MIN(w.temperature),
               MAX(w.temperature)
        FROM weather_records w
        JOIN cities c ON w.city_id = c.city_id
        GROUP BY c.city_name
    """)

    rows = cursor.fetchall()

    with open("reports/temperature_trends.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["City", "Avg Temp", "Min Temp", "Max Temp"])
        writer.writerows(rows)

    conn.close()


def generate_rainfall_report():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT c.city_name,
               SUM(w.rainfall)
        FROM weather_records w
        JOIN cities c ON w.city_id = c.city_id
        GROUP BY c.city_name
    """)

    rows = cursor.fetchall()

    with open("reports/rainfall_summary.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["City", "Total Rainfall"])
        writer.writerows(rows)

    conn.close()


def generate_system_summary():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM weather_records")
    weather_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM api_logs")
    api_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM data_quality_logs")
    dq_count = cursor.fetchone()[0]

    conn.close()

    with open("reports/system_summary.txt", "w") as f:
        f.write("Weather Data Pipeline Report\n")
        f.write("---------------------------\n")
        f.write(f"Total Weather Records: {weather_count}\n")
        f.write(f"Total API Calls: {api_count}\n")
        f.write(f"Data Quality Issues: {dq_count}\n")