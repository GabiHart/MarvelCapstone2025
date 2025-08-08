# features/alerts.py

import tkinter as tk
import threading

def trigger_red_alert():
    alert_window = tk.Toplevel()
    alert_window.title("RED ALERT")
    alert_window.geometry("400x200")
    alert_window.configure(bg="red")

    label = tk.Label(alert_window, text="RED ALERT", font=("Arial", 32, "bold"), fg="white", bg="red")
    label.pack(expand=True)

    # Optional: play sound in background thread if you add sound later
    def play_sound():
        pass  # Add sound playback here later

    threading.Thread(target=play_sound, daemon=True).start()

    # Auto-close after 5 seconds
    alert_window.after(5000, alert_window.destroy)
