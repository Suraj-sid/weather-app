
from flask import Flask, request, render_template
from datetime import datetime
import requests

app = Flask(__name__)

# Weather descriptions
CODES = {
    0: "Clear sky", 1: "Mainly clear", 2: "Partly cloudy", 3: "Overcast",
    45: "Fog", 48: "Rime fog",
    51: "Light drizzle", 53: "Moderate drizzle", 55: "Dense drizzle",
    61: "Slight rain", 63: "Moderate rain", 65: "Heavy rain",
    71: "Slight snow", 73: "Moderate snow", 75: "Heavy snow",
    80: "Rain showers", 81: "Moderate rain showers",
    82: "Heavy rain showers",
    95: "Thunderstorm", 96: "Thunderstorm with hail",
    99: "Thunderstorm with heavy hail",
}

# Weather icons
ICONS = {
    0: "☀️", 1: "🌤️", 2: "⛅", 3: "☁️",
    45: "🌫️", 48: "🌫️",
    51: "🌦️", 53: "🌦️", 55: "🌧️",
    61: "🌧️", 63: "🌧️", 65: "⛈️",
    71: "🌨️", 73: "❄️", 75: "❄️",
    80: "🌦️", 81: "🌧️", 82: "⛈️",
    95: "⛈️", 96: "⛈️", 99: "⛈️",
}


@app.route("/", methods=["GET", "POST"])
def home():

    weather = None
    error = None
    city = ""

    if request.method == "POST":

        city = request.form.get("city", "").strip()

        if not city:
            error = "Please enter a city name."

        else:
            try:
                # Get city coordinates (India only)
                geo = requests.get(
                    "https://geocoding-api.open-meteo.com/v1/search",
                    params={
                        "name": city,
                        "count": 10,
                        "language": "en",
                        "countryCode": "IN"
                    },
                    timeout=10
                )

                geo.raise_for_status()
                results = geo.json().get("results", [])

                if not results:
                    error = "City not found in India. Check the spelling."

                else:
                    place = results[0]

                    # Get weather information
                    response = requests.get(
                        "https://api.open-meteo.com/v1/forecast",
                        params={
                            "latitude": place["latitude"],
                            "longitude": place["longitude"],
                            "current": (
                                "temperature_2m,relative_humidity_2m,"
                                "apparent_temperature,precipitation,"
                                "weather_code,wind_speed_10m"
                            ),
                            "timezone": "auto"
                        },
                        timeout=10
                    )

                    response.raise_for_status()

                    current = response.json()["current"]
                    code = current["weather_code"]

                    # Format date and time
                    formatted_time = datetime.fromisoformat(
                        current["time"]
                    ).strftime("%A, %d %B %Y · %I:%M %p")

                    # Prepare weather data
                    weather = {
                        "city": place["name"],
                        "country": place.get("country", ""),
                        "time": formatted_time,
                        "condition": CODES.get(code, "Unknown"),
                        "icon": ICONS.get(code, "🌡️"),
                        "temp": current["temperature_2m"],
                        "feels": current["apparent_temperature"],
                        "humidity": current["relative_humidity_2m"],
                        "wind": current["wind_speed_10m"],
                        "rain": current["precipitation"]
                    }

            except requests.RequestException:
                error = "Unable to get weather. Check your internet connection."

            except (KeyError, TypeError, ValueError):
                error = "Unable to read weather data. Please try again."

    return render_template(
        "index.html",
        weather=weather,
        error=error,
        city=city
    )


if __name__ == "__main__":
    app.run(debug=True)
