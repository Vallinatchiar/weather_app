import requests
from tkinter import *

def get_weather():
    city = city_entry.get()
    api_key = "YOUR_API_KEY"  # Replace this with your OpenWeatherMap API key
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    try:
        response = requests.get(url)
        data = response.json()

        if data["cod"] == 200:
            temp = data["main"]["temp"]
            desc = data["weather"][0]["description"]
            result_label.config(text=f"{city.title()}:\n{temp}°C, {desc}")
        else:
            result_label.config(text="City not found 😞")
    except:
        result_label.config(text="Network error. Try again.")

# GUI Setup
root = Tk()
root.title("Weather App")
root.geometry("300x200")

city_entry = Entry(root, width=30)
city_entry.pack(pady=10)
city_entry.insert(0, "Enter City Name")

get_button = Button(root, text="Get Weather", command=get_weather)
get_button.pack()
result_label = Label(root, text="", font=("Helvetica", 12), pady=10)
result_label.pack()

root.mainloop()

