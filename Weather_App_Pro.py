import customtkinter as ctk
from tkinter import messagebox
from PIL import Image, ImageTk
import requests
import geocoder
import matplotlib.pyplot as plt
from io import BytesIO
from datetime import datetime

# إعداد الواجهة
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.geometry("800x600")
app.title("Weather Forecast App")

current_language = "en"

def toggle_language():
    global current_language
    current_language = "ar" if current_language == "en" else "en"
    update_labels()

def get_location():
    try:
        g = geocoder.ip('me')
        return g.city
    except:
        return None

def get_weather(city):
    API_KEY = "a40507d8eef0f1624c47619af250dc01"
    url = f"http://api.openweathermap.org/data/2.5/forecast?q={city}&appid={API_KEY}&units=metric&lang={current_language}"
    try:
        response = requests.get(url)
        data = response.json()
        if data.get("cod") != "200":
            messagebox.showerror("Error", "City not found" if current_language == "en" else "لم يتم العثور على المدينة")
            return

        forecasts = data["list"]
        daily_summary = {}

        for forecast in forecasts:
            dt_txt = forecast["dt_txt"]
            date = dt_txt.split(" ")[0]
            if date not in daily_summary:
                daily_summary[date] = {
                    "temp": forecast["main"]["temp"],
                    "desc": forecast["weather"][0]["description"],
                    "icon": forecast["weather"][0]["icon"]
                }

        info = ""
        temps = []
        days = []
        for i, (day, summary) in enumerate(daily_summary.items()):
            if i >= 5: break
            temp = summary["temp"]
            desc = summary["desc"]
            icon_code = summary["icon"]
            temps.append(temp)
            days.append(day)
            info += f"{day}: {temp}°C - {desc}\n"

        info_label.configure(text=info)

        # رسم بياني
        plt.figure(figsize=(6, 3))
        plt.plot(days, temps, marker='o', color='blue')
        plt.title("Temperature Forecast" if current_language == "en" else "توقع درجات الحرارة")
        plt.xlabel("Day" if current_language == "en" else "اليوم")
        plt.ylabel("Temp (°C)" if current_language == "en" else "درجة الحرارة")
        plt.tight_layout()
        buf = BytesIO()
        plt.savefig(buf, format='png')
        buf.seek(0)
        img = Image.open(buf)
        img = img.resize((400, 200))
        img = ImageTk.PhotoImage(img)
        graph_label.configure(image=img)
        graph_label.image = img

    except Exception as e:
        messagebox.showerror("Error", "An error occurred while fetching weather data" if current_language == "en" else "حدث خطأ أثناء جلب بيانات الطقس")

location_entry = ctk.CTkEntry(app, width=300, placeholder_text="Enter city name")
location_entry.pack(pady=10)

search_button = ctk.CTkButton(app, text="Search", command=lambda: get_weather(location_entry.get()))
search_button.pack()

auto_loc_button = ctk.CTkButton(app, text="Detect My Location", command=lambda: location_entry.insert(0, get_location()))
auto_loc_button.pack(pady=5)

toggle_lang_button = ctk.CTkButton(app, text="Switch Language", command=toggle_language)
toggle_lang_button.pack(pady=5)

info_label = ctk.CTkLabel(app, text="", wraplength=700, justify="left")
info_label.pack(pady=10)

graph_label = ctk.CTkLabel(app, text="")
graph_label.pack(pady=5)

def update_labels():
    if current_language == "ar":
        location_entry.configure(placeholder_text="أدخل اسم المدينة")
        search_button.configure(text="بحث")
        toggle_lang_button.configure(text="تغيير اللغة")
        auto_loc_button.configure(text="تحديد موقعي تلقائيًا")
    else:
        location_entry.configure(placeholder_text="Enter city name")
        search_button.configure(text="Search")
        toggle_lang_button.configure(text="Switch Language")
        auto_loc_button.configure(text="Detect My Location")

update_labels()
app.mainloop()
