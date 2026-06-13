import os
from datetime import datetime
import requests


def get_weather():
    """Fetches weather data for a default location from wttr.in in format-specific text."""
    try:
        # Using format=3 gives a nice one-liner: "City: ⛅️ +12°C 💨 15km/h"
        response = requests.get("https://wttr.in?format=3", timeout=10)
        if response.status_code == 200:
            return response.text.strip()
        return "Weather data temporarily unavailable."
    except Exception as e:
        return f"Error fetching weather: {e}"


def get_quote():
    """Fetches a daily motivational quote from ZenQuotes API."""
    try:
        response = requests.get("https://zenquotes.io/api/today", timeout=10)
        if response.status_code == 200:
            data = response.json()
            if isinstance(data, list) and len(data) > 0:
                quote = data[0].get("q", "Keep pushing forward.")
                author = data[0].get("a", "Unknown")
                return f'"{quote}" — *{author}*'
        return '"Believe you can and you\'re halfway there." — *Theodore Roosevelt* (Fallback)'
    except Exception as e:
        return f"Error fetching quote: {e}"


def generate_daily_summary():
    """Compiles fetched data into a formatted daily summary markdown report."""
    print("Fetching live data for Pulse...")

    weather = get_weather()
    quote = get_quote()
    today_str = datetime.now().strftime("%Y-%m-%d")

    # Format the summary markdown report
    summary_md = f"""# Daily Pulse Report — {today_str}

## 🌤️ Weather Update
{weather}

## 💡 Daily Inspiration
{quote}

---
*Generated automatically via Python & GitHub Actions.*
"""

    print("\n--- Generated Summary ---")
    print(summary_md)

    # Save to a downloadable markdown summary file
    filename = f"pulse_summary_{today_str}.md"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(summary_md)

    print(f"Success! Report saved locally as '{filename}'")


if __name__ == "__main__":
    generate_daily_summary()