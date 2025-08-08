import requests
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from io import BytesIO
from PIL import ImageTk, Image
import tkinter as tk

# Marvel-themed color palette
COLOR_PALETTE = ["#FF0000", "#FFD700"]  # Red and Gold


def fetch_temperature(city, api_key):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        return data["main"]["temp"]
    except:
        return None


def show_comparison_chart(container, city1, city2, api_key, animate=False):
    temp1 = fetch_temperature(city1, api_key)
    temp2 = fetch_temperature(city2, api_key)

    if temp1 is None or temp2 is None:
        label = tk.Label(container, text="Weather data unavailable.", fg="lime", bg="black", font=("Helvetica", 16, "bold"))
        label.pack()
        return

    fig, ax = plt.subplots(figsize=(5, 3), facecolor="black")
    fig.subplots_adjust(left=0.2, right=0.95, top=0.85, bottom=0.2)

    bars = ax.bar([city1, city2], [0, 0], color=COLOR_PALETTE)
    ax.set_title("City Temperature Comparison", color="white")
    ax.set_ylabel("Temperature (°C)", color="white")
    ax.tick_params(axis='x', colors='white')
    ax.tick_params(axis='y', colors='white')
    ax.set_facecolor("black")

    def animate_bars(i):
        max_height = max(temp1, temp2)
        step = max_height / 10
        bars[0].set_height(min(i * step, temp1))
        bars[1].set_height(min(i * step, temp2))

    if animate:
        ani = FuncAnimation(fig, animate_bars, frames=11, interval=100, repeat=False)
    else:
        bars[0].set_height(temp1)
        bars[1].set_height(temp2)

    buf = BytesIO()
    plt.savefig(buf, format="png", bbox_inches="tight")
    buf.seek(0)
    plt.close(fig)

    img = Image.open(buf)
    tk_img = ImageTk.PhotoImage(img)

    chart_label = tk.Label(container, image=tk_img, bg="black")
    chart_label.image = tk_img
    chart_label.pack()
