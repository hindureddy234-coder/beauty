import json
from urllib.error import HTTPError
from urllib.parse import quote_plus
from urllib.request import urlopen

BASE_URL = "https://wttr.in"


def get_weather(city_name: str) -> dict:
    if not city_name:
        return {"error": "City name cannot be empty."}

    url = f"{BASE_URL}/{quote_plus(city_name)}?format=j1"

    try:
        with urlopen(url, timeout=10) as response:
            data = response.read().decode("utf-8")
            return json.loads(data)
    except HTTPError as error:
        return {"error": f"HTTP error {error.code}: {error.reason}"}
    except Exception as error:
        return {"error": str(error)}


def format_weather(data: dict) -> str:
    if "error" in data:
        return f"Error: {data['error']}"

    current = data.get("current_condition", [{}])[0]
    weather = data.get("weather", [{}])[0]
    nearest_area = data.get("nearest_area", [{}])[0]

    location = nearest_area.get("areaName", [{}])[0].get("value", "Unknown")
    region = nearest_area.get("region", [{}])[0].get("value", "")
    country = nearest_area.get("country", [{}])[0].get("value", "")

    return (
        f"Weather for {location}, {region}, {country}\n"
        f"Condition: {current.get('weatherDesc', [{}])[0].get('value', 'N/A')}\n"
        f"Temperature: {current.get('temp_C', 'N/A')}°C / {current.get('temp_F', 'N/A')}°F\n"
        f"Feels like: {current.get('FeelsLikeC', 'N/A')}°C / {current.get('FeelsLikeF', 'N/A')}°F\n"
        f"Humidity: {current.get('humidity', 'N/A')}%\n"
        f"Wind speed: {current.get('windspeedKmph', 'N/A')} km/h\n"
        f"Precipitation: {current.get('precipMM', 'N/A')} mm\n"
    )


if __name__ == "__main__":
    city = input("Enter city name: ").strip()
    if not city:
        print("City name cannot be empty.")
    else:
        result = get_weather(city)
        print(format_weather(result))
