import tkinter as tk
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import pandas as pd
import requests
from matplotlib.animation import FuncAnimation


def show_comparison_chart(root, city1, city2, api_key, animate=False):
    fig = Figure(figsize=(6, 4), dpi=100)
    ax = fig.add_subplot(111)

    temps = []
    labels = []

    for city in [city1, city2]:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        try:
            data = requests.get(url).json()
            temp = data["main"]["temp"]
            temps.append(temp)
            labels.append(city)
        except:
            temps.append(0)
            labels.append(f"{city} (error)")

    bars = ax.bar(labels, temps, color=["#FF0000", "#FFD700"])
    ax.set_title("City Temperature Comparison", color="white")
    ax.set_ylabel("Temperature (°C)", color="white")
    ax.set_facecolor("black")
    fig.patch.set_facecolor("black")
    ax.tick_params(colors='white')
    [spine.set_color("white") for spine in ax.spines.values()]

    if animate:
        def update(frame):
            for bar, new_height in zip(bars, temps):
                bar.set_height(new_height * (frame / 10))
        anim = FuncAnimation(fig, update, frames=10, interval=100, repeat=False)

    canvas = FigureCanvasTkAgg(fig, master=root)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)


def load_csv_weather_data(root, filepath, animate=False):
    df = pd.read_csv(filepath)
    if "City" in df.columns and "Temperature" in df.columns:
        fig = Figure(figsize=(6, 4), dpi=100)
        ax = fig.add_subplot(111)
        bars = ax.bar(df["City"], df["Temperature"], color="#ccff99")
        ax.set_title("CSV Weather Data")
        ax.set_ylabel("Temperature (°C)")

        if animate:
            def update(frame):
                for bar in bars:
                    bar.set_height(bar.get_height() * (frame / 10))
            anim = FuncAnimation(fig, update, frames=10, interval=100, repeat=False)

        canvas = FigureCanvasTkAgg(fig, master=root)
        canvas.draw()
        canvas.get_tk_widget().pack()


def export_weather_charts(root):
    from tkinter import messagebox
    messagebox.showinfo("Export", "Chart export functionality coming soon!")
