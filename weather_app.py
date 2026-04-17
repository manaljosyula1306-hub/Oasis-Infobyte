
import tkinter as tk
import requests
from PIL import Image, ImageTk

API_KEY = "9b797c796d1d8f1b30f186ced4df35d7"

# --- WINDOW ---
root = tk.Tk()
root.title("softsky ☁️")
root.geometry("400x600")
root.configure(bg="#fcefee")  # soft pink

# --- FUNCTIONS ---
def get_weather():
    city = city_entry.get().strip()

    if city == "":
        details_label.config(text="enter a city 😭")
        return

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    
    response = requests.get(url)
    data = response.json()

    print(data)

    if str(data["cod"]) != "200":
        details_label.config(text=data["message"])
        temp_label.config(text="--°")
        mood_label.config(text="")
        return

    temp = round(data["main"]["temp"])
    humidity = data["main"]["humidity"]
    condition = data["weather"][0]["main"]

    temp_label.config(text=f"{temp}°")
    details_label.config(text=f"{condition.lower()} • {humidity}% humidity")

    if condition == "Rain":
        mood_label.config(text="stay cozy inside 🕯️")
    elif condition == "Clear":
        mood_label.config(text="sunshine looks good on you ☀️")
    elif condition == "Clouds":
        mood_label.config(text="soft sky kinda day ☁️")
    else:
        mood_label.config(text="just vibing 🌿")


# --- UI ---

title = tk.Label(root, text="softsky", font=("Quicksand", 20), bg="#fcefee", fg="#5a5a5a")
title.pack(pady=10)

city_entry = tk.Entry(root, font=("Quicksand", 14), justify="center", bd=0)
city_entry.pack(pady=10, ipady=5)

search_btn = tk.Button(root, text="check weather", command=get_weather,
                       bg="#ffd6e0", fg="#5a5a5a", bd=0,
                       font=("Quicksand", 12))
search_btn.pack(pady=10)

temp_label = tk.Label(root, text="--°", font=("Quicksand", 60),
                      bg="#fcefee", fg="#5a5a5a")
temp_label.pack(pady=20)

details_label = tk.Label(root, text="", font=("Quicksand", 12),
                         bg="#fcefee", fg="#7a7a7a")
details_label.pack()

mood_label = tk.Label(root, text="", font=("Quicksand", 12, "italic"),
                      bg="#fcefee", fg="#9a9a9a")
mood_label.pack(pady=10)

footer = tk.Label(root, text="made with ☁️", font=("Quicksand", 10),
                  bg="#fcefee", fg="#b0b0b0")
footer.pack(side="bottom", pady=10)

root.mainloop()
