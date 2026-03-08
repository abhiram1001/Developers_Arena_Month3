from src.database import get_connection


def check_system_health():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM weather_records")
    weather_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM api_logs")
    api_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM data_quality_logs")
    dq_count = cursor.fetchone()[0]

    conn.close()

    print("System Health Report")
    print("---------------------")
    print(f"Weather Records: {weather_count}")
    print(f"API Calls Logged: {api_count}")
    print(f"Data Quality Issues: {dq_count}")