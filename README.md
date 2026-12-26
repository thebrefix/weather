# Weather

A simple weather app built with Python and Flask using the OpenWeather API. It works both in the terminal (CLI) and on the web.

**Repository:** [github.com/thebrefix/weather](https://github.com/thebrefix/weather)  
**Live Demo:** [weather-phi-ashy-19.vercel.app](https://weather-phi-ashy-19.vercel.app)

## Features

- Check real-time temperature, humidity, and weather condition for any city
- Detect weather automatically using your current location
- Clean web interface deployed on Vercel
- Lightweight CLI tool (`weather.py`)

## Getting Started

### Local Setup

1. Clone the repository:

   ```bash
   git clone [https://github.com/thebrefix/weather.git](https://github.com/thebrefix/weather.git)
   cd weather
   ```

2. Create a virtual environment and install dependencies:

   ```bash
   python -m venv venv
   pip install -r requirements.txt
   ```

3. Copy `.env.example` to `.env` and add your OpenWeather API key:

   ```text
   OPENWEATHER_API_KEY=your_api_key_here
   ```

4. Run the app:
   - **Web app:** `python app.py`
   - **CLI:** `python weather.py`

## Technologies

- Python
- Flask
- OpenWeather API
- Vercel

## Contributing

Contributions are welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) for setup and guidelines.

## License

This project is licensed under the MIT License.