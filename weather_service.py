import requests
import re
from datetime import datetime


# ============================================================
# Extract city from query
# ============================================================

def extract_city(query):

    query = query.lower()

    # patterns = [
    #     r"weather in ([a-zA-Z ]+)",
    #     r"temperature in ([a-zA-Z ]+)",
    #     r"forecast in ([a-zA-Z ]+)",
    #     r"time and weather in ([a-zA-Z ]+)"
    # ]
    patterns = [
        r"weather in ([a-zA-Z ]+)",
        r"weather for ([a-zA-Z ]+)",
        r"temperature in ([a-zA-Z ]+)",
        r"forecast in ([a-zA-Z ]+)",
        r"time and weather in ([a-zA-Z ]+)",
        r"time and weather for ([a-zA-Z ]+)",
        r"current weather in ([a-zA-Z ]+)",
        r"current weather for ([a-zA-Z ]+)"
    ]
    for pattern in patterns:

        match = re.search(pattern, query)

        if match:
            return match.group(1).strip()

    return None


# ============================================================
# Get coordinates dynamically
# ============================================================

def get_coordinates(city):

    url = (
        f"https://geocoding-api.open-meteo.com/v1/search?"
        f"name={city}&count=1"
    )

    response = requests.get(url)
    data = response.json()

    results = data.get("results")

    if not results:
        return None

    return (
        results[0]["latitude"],
        results[0]["longitude"],
        results[0]["name"],
        results[0]["country"]
    )


# ============================================================
# Get weather
# ============================================================

def get_weather(query):

    city = extract_city(query)

    if not city:
        return "Please specify a city name."

    location = get_coordinates(city)

    if not location:
        return f"Could not find weather data for '{city}'."

    lat, lon, city_name, country = location

    url = (
        f"https://api.open-meteo.com/v1/forecast?"
        f"latitude={lat}&longitude={lon}"
        f"&current_weather=true"
    )

    response = requests.get(url)
    data = response.json()

    current = data.get("current_weather", {})

    return f"""
Current Weather in {city_name}, {country}

- Temperature : {current.get('temperature')}°C
- Wind Speed  : {current.get('windspeed')} km/h
- Time         : {current.get('time')}

Current Local Time:
- {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""