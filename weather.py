import requests
import argparse
import sys

GEOCODE_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

def get_coordinates(location: str):
    """Convert city or town name to latitude/longitude."""
    params = {"name": location, "count": 1, "language": "en"}
    response = requests.get(GEOCODE_URL, params=params)
    if response.status_code != 200 or not response.json().get("results"):
        print(f"Error: Could not find location '{location}'. Check spelling or try a nearby town.")
        sys.exit(1)
    result = response.json()["results"][0]
    return result["latitude"], result["longitude"], result["name"], result.get("country")

def get_weather(lat: float, lon: float):
    """Fetch current weather and today's forecast in Celsius and km/h."""
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": ["temperature_2m", "apparent_temperature", "weather_code", "wind_speed_10m", "relative_humidity_2m"],
        "daily": ["temperature_2m_max", "temperature_2m_min", "precipitation_probability_max", "weather_code"],
        "temperature_unit": "celsius",
        "wind_speed_unit": "kmh",
        "precipitation_unit": "mm",
        "timezone": "auto"
    }
    response = requests.get(WEATHER_URL, params=params)
    if response.status_code != 200:
        print("Error fetching weather data.")
        sys.exit(1)
    return response.json()

def weather_code_to_text(code: int) -> str:
    """Convert WMO weather code to readable description."""
    codes = {
        0: "Clear sky", 1: "Mainly clear", 2: "Partly cloudy", 3: "Overcast",
        45: "Fog", 48: "Depositing rime fog",
        51: "Light drizzle", 53: "Drizzle", 55: "Heavy drizzle",
        61: "Slight rain", 63: "Rain", 65: "Heavy rain",
        71: "Slight snow", 73: "Snow", 75: "Heavy snow",
        80: "Slight rain showers", 81: "Rain showers", 82: "Violent rain showers",
        95: "Thunderstorm", 96: "Thunderstorm with hail", 99: "Thunderstorm with heavy hail"
    }
    return codes.get(code, "Unknown")

def print_weather(data, location_name, country):
    current = data["current"]
    daily = data["daily"]

    temp = current["temperature_2m"]
    feels = current["apparent_temperature"]
    desc = weather_code_to_text(current["weather_code"])
    humidity = current["relative_humidity_2m"]
    wind = current["wind_speed_10m"]

    location_str = f"{location_name}{', ' + country if country else ''}"

    print(f"\nWeather for {location_str}")
    print(f"Current: {temp}°C (feels like {feels}°C) - {desc}")
    print(f"Humidity: {humidity}% | Wind: {wind} km/h\n")

    print("Today's forecast:")
    print(f"Maximum: {daily['temperature_2m_max'][0]}°C | Minimum: {daily['temperature_2m_min'][0]}°C")
    print(f"Chance of precipitation: {daily['precipitation_probability_max'][0]}%")
    print(f"Condition: {weather_code_to_text(daily['weather_code'][0])}\n")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Simple UK Weather CLI Tool (Celsius default)")
    parser.add_argument("location", help="City or town name (e.g., London, Birmingham)")

    args = parser.parse_args()

    lat, lon, name, country = get_coordinates(args.location)
    weather_data = get_weather(lat, lon)
    print_weather(weather_data, name, country)