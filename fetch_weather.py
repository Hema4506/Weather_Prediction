import requests

API_KEY = "YOUR_API_KEY"


def get_live_weather(city="Rajahmundry"):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    res = requests.get(url).json()

    main = res["main"]
    wind = res["wind"]
    clouds = res["clouds"]

    return {
        "pressure": main["pressure"],
        "maxtemp": main["temp_max"],
        "temperature": main["temp"],
        "mintemp": main["temp_min"],
        "dewpoint": 0,  # API doesn't give directly
        "humidity": main["humidity"],
        "cloud": clouds["all"],
        "sunshine": 0,
        "windspeed": wind["speed"]
    }
