import requests

city = str(input("Enter thr namr of thr city:"))
API_KEY = "YOUR_API_KEY"

url = url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"


response = requests.get(url)
data = response.json()

if response.status_code == 200:
    tempearture = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    weather = data["weather"][0]["description"]

    print(f"\nWeather in {city}")
    print(f"Temperature:{tempearture}*c")
    print(f"Humidity:{humidity}%")
    print(f"Condition: {weather.capitalize()}")

else:
    print("Oops!! City not Found!")
