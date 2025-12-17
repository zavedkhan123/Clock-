import requests
import pyfiglet
from colorama import Fore, init
from datetime import datetime

# Initialize colorama
init(autoreset=True)

# YOUR OpenWeather API key
API_KEY = "74caa08407322e4e55b3e255e322c394"  # <-- put your real API key here
q
# Exact location (your village)
lat = 27.098254
lon = 82.792969

# ASCII banner
ascii_banner = pyfiglet.figlet_format("Gaon bargadwa")
print(Fore.CYAN + ascii_banner)

# Show location
print(Fore.YELLOW + "📍 Location: Your Village, Bansi, Siddharth Nagar, Uttar Pradesh (PIN: 272153)\n")

print(Fore.GREEN + "✅ Type 'weather' to see the weather")
print(Fore.GREEN + "✅ Type 'time now' to see the current date & time")
print(Fore.GREEN + "✅ Type 'exit' or 'bye' to quit\n")

while True:
    command = input(Fore.WHITE + "👉 Enter command: ").lower()

    if command == "weather":
        print(Fore.BLUE + "\nFetching weather... ⛅\n")
        url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            temp = data['main']['temp']
            feels_like = data['main']['feels_like']
            weather_desc = data['weather'][0]['description'].capitalize()
            humidity = data['main']['humidity']
            wind_speed = data['wind']['speed']

            print(Fore.GREEN + "🌤 Weather Summary:")
            print(Fore.MAGENTA + f"   🌡 Temperature     : {temp}°C (Feels like {feels_like}°C)")
            print(Fore.BLUE + f"   ☁️ Condition       : {weather_desc}")
            print(Fore.YELLOW + f"   💧 Humidity        : {humidity}%")
            print(Fore.CYAN + f"   🍃 Wind Speed      : {wind_speed} m/s\n")
        else:
            print(Fore.RED + "\n⚠️ Error fetching weather data:")
            print(Fore.RED + f"Status code: {response.status_code}")
            print(Fore.RED + response.text + "\n")

    elif command == "time now":
        now = datetime.now()
        current_time = now.strftime("%H:%M:%S")
        current_date = now.strftime("%A, %d %B %Y")
        print(Fore.GREEN + f"\n⏰ Current Time: {current_time}")
        print(Fore.MAGENTA + f"📅 Current Date: {current_date}\n")

    elif command in ["exit", "bye", "quit"]:
        print(Fore.RED + "\n👋 Goodbye! Take care.")
        break

    else:
        print(Fore.YELLOW + "\n❓ Unknown command! Please type 'weather', 'time now' or 'exit'\n")