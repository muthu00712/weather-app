import requests

API_KEY = "7a16d48976e319cdc22c7c6649394065"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

city = input("Enter city name: ")

params = {
    'q': city,
    'appid': API_KEY,
    'units': 'metric'
}

response = requests.get(BASE_URL, params=params)
data = response.json()

if data['cod'] == 200:
    temp = data['main']['temp']
    weather = data['weather'][0]['description']

    print(f"🏙️City: {city}")
    print(f"🌡️Temperature: {temp}°C")
    print(f"☁️Weather: {weather}")

    if temp > 30:
        print("🔥It's quite hot, stay hydrated!")
    elif temp < 15:
        print("🧥It's cold, wear warm clothes!")
    else:
        print("😊The weather is nice today!")
else:
    print("⚠️City not found. Please check the spelling.")
