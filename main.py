from weather import get_weather

print("=" * 40)
print("      WEATHER DASHBOARD")
print("=" * 40)

print("\nWelcome!")

while True:
    city = input("\nEnter a city (or type 'exit'): ")

    if city.lower() == "exit":
        print("Goodbye!")
        break

    get_weather(city)
    
    