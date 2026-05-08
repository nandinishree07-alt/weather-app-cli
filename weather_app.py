import requests

# Enter your API key here
API_KEY = "5ae30676317116f99a2c60d2f926de57"

# Input city name
city = input("Enter city name: ")

# API URL
url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

# Send request
response = requests.get(url)

# Convert response to JSON
data = response.json()

# Check city found
if response.status_code == 200:

    temperature = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    weather = data["weather"][0]["description"]

    print("\n🌤 Weather Information")
    print("----------------------")
    print(f"📍 City: {city}")
    print(f"🌡 Temperature: {temperature}°C")
    print(f"💧 Humidity: {humidity}%")
    print(f"☁ Condition: {weather}")

else:
    print("❌ City not found or API error.")