from flask import Flask, render_template, request
from weather import get_weather, get_weather_by_coords

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    weather = None
    if request.method == "POST":
        lat = request.form.get("lat")
        lon = request.form.get("lon")
        if lat and lon:
            weather = get_weather_by_coords(lat, lon)
        else:
            city = request.form.get("city", "")
            weather = get_weather(city)
    return render_template("index.html", weather=weather)


if __name__ == "__main__":
    app.run(debug=True)