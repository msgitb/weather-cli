import sys
import os
import requests
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
console = Console()

if not API_KEY:
    console.print(
        "[red]Error: OPENWEATHER_API_KEY not found in environment variables[/red]"
    )
    sys.exit(1)


def get_weather(city):
    params = {"q": city, "appid": API_KEY, "units": "metric"}
    response = requests.get(BASE_URL, params=params)

    if response.status_code == 404:
        console.print(f"[red]City '{city}' not found.[/red]")
        sys.exit(1)

    if response.status_code != 200:
        console.print(f"[red]API error: {response.status_code}[/red]")
        sys.exit(1)

    return response.json()


def display_weather(data):
    city = data["name"]
    country = data["sys"]["country"]
    temp = data["main"]["temp"]
    feels_like = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]
    description = data["weather"][0]["description"].capitalize()
    wind = data["wind"]["speed"]

    content = Text()
    content.append(f"{description}\n\n", style="bold yellow")
    content.append(f"🌡  Temperature:  ", style="bold")
    content.append(f"{temp}°C\n", style="cyan")
    content.append(f"🤔 Feels like:   ", style="bold")
    content.append(f"{feels_like}°C\n", style="cyan")
    content.append(f"💧 Humidity:     ", style="bold")
    content.append(f"{humidity}%\n", style="cyan")
    content.append(f"💨 Wind speed:   ", style="bold")
    content.append(f"{wind} m/s", style="cyan")

    panel = Panel(
        content,
        title=f"[bold green]{city}, {country}[/bold green]",
        border_style="green",
    )
    console.print(panel)


def main():
    if len(sys.argv) < 2:
        console.print("[red]Usage: python main.py <city>[/red]")
        sys.exit(1)

    city = sys.argv[1]
    data = get_weather(city)
    display_weather(data)


main()
