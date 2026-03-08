from src.database import get_connection

conn = get_connection()
cursor = conn.cursor()

cursor.execute("SELECT * FROM weather_records;")
rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()