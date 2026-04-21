import tkinter as tk
from tkinter import ttk, messagebox
import requests

API_KEY = "a40507d8eef0f1624c47619af250dc01"

def get_weather():
    city = city_entry.get()
    if not city:
        messagebox.showwarning("تنبيه", "من فضلك أدخل اسم المدينة.")
        return

    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url)
        response.raise_for_status()

        data = response.json()
        temperature = data['main']['temp']
        humidity = data['main']['humidity']
        pressure = data['main']['pressure']
        wind_speed = data['wind']['speed']
        rain = data.get('rain', {}).get('1h', 0)
        description = data['weather'][0]['description'].capitalize()

        temp_var.set(f"{temperature} °C")
        humidity_var.set(f"{humidity} %")
        wind_var.set(f"{wind_speed} km/h")
        pressure_var.set(f"{pressure} hPa")
        rain_var.set(f"{rain} %")
        desc_var.set(description)

    except requests.exceptions.HTTPError:
        messagebox.showerror("خطأ", "لم يتم العثور على المدينة.")
    except requests.exceptions.ConnectionError:
        messagebox.showerror("خطأ في الاتصال", "تحقق من اتصال الإنترنت.")
    except Exception as e:
        messagebox.showerror("خطأ غير متوقع", str(e))


root = tk.Tk()
root.title("Weather App Project")
root.geometry("400x350")
root.resizable(False, False)

mainframe = ttk.Frame(root, padding="10")
mainframe.pack(fill="both", expand=True)


ttk.Label(mainframe, text="📍 المدينة:").grid(row=0, column=0, sticky="w")
city_entry = ttk.Entry(mainframe, width=30)
city_entry.grid(row=0, column=1, padx=5)
search_btn = ttk.Button(mainframe, text="🔍 بحث", command=get_weather)
search_btn.grid(row=0, column=2, padx=5)


temp_var = tk.StringVar()
humidity_var = tk.StringVar()
wind_var = tk.StringVar()
pressure_var = tk.StringVar()
rain_var = tk.StringVar()
desc_var = tk.StringVar()


weather_data = [
    ("🌡️ درجة الحرارة:", temp_var),
    ("💧 الرطوبة:", humidity_var),
    ("🌬️ سرعة الرياح:", wind_var),
    ("📈 الضغط:", pressure_var),
    ("🌧️ فرصة المطر:", rain_var),
    ("⛅ وصف السماء:", desc_var)
]

for i, (label_text, var) in enumerate(weather_data, start=1):
    ttk.Label(mainframe, text=label_text).grid(row=i, column=0, sticky="w", pady=3)
    ttk.Label(mainframe, textvariable=var).grid(row=i, column=1, sticky="w", columnspan=2)

root.mainloop()
