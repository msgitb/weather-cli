# Weather CLI

A simple command-line weather application that displays current weather information for any city.

## Features

- Get current weather for any city
- Display temperature, feels-like temperature, humidity, and wind speed
- Beautiful formatted output using Rich library
- Error handling for invalid cities and API issues

## Requirements

- Python 3.12+
- Dependencies: `requests`, `rich`

## Installation

1. Clone the repository:

```bash
git clone https://github.com/yourusername/weather-cli.git
cd weather-cli
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

Or if using uv:

```bash
uv pip install -r requirements.txt
```

## Usage

```bash
python main.py <city_name>
```

Example:

```bash
python main.py London
```

## API

This project uses the [OpenWeatherMap API](https://openweathermap.org/api) to fetch weather data.

## License

MIT License - See LICENSE file for details

## Contributing

Contributions are welcome! Feel free to open issues or submit pull requests.
