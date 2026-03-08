import requests
import os
from dotenv import load_dotenv
import time
from src.database import get_connection

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")
BASE_URL = os.getenv("BASE_URL")


def log_api_call(status_code, response_time, error_message=None):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO api_logs (status_code, response_time_ms, error_message)
        VALUES (?, ?, ?)
    """, (status_code, response_time, error_message))

    conn.commit()
    conn.close()


def fetch_weather(city_name):
    params = {
        "q": city_name,
        "appid": API_KEY,
        "units": "metric"
    }

    start_time = time.time()

    try:
        response = requests.get(BASE_URL, params=params)
        response_time = int((time.time() - start_time) * 1000)

        if response.status_code == 200:
            log_api_call(response.status_code, response_time)
            return response.json()
        else:
            log_api_call(response.status_code, response_time, response.text)
            return None

    except Exception as e:
        log_api_call(500, 0, str(e))
        return None