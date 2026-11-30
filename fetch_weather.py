"""Fetch one day of weather from the practice API."""
import sys

import requests

BASE_URL = "http://127.0.0.1:8001/daily"


def fetch_day(day):
    response = requests.get(BASE_URL, params={"date": day})
    return response.json()


def rain_mm(reading):
    return reading.get("precip_mm", 0)


if __name__ == "__main__":
    day = sys.argv[1] if len(sys.argv) > 1 else "2026-03-01"
    reading = fetch_day(day)
    print(reading["date"], "rain_mm =", rain_mm(reading))
