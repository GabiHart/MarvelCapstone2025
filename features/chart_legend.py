import tkinter as tk

def add_chart_icon_legend():
    legend_window = tk.Toplevel()
    legend_window.title("Chart Icon Legend")
    legend_window.geometry("400x200")
    legend_window.configure(bg="#1f1f1f")

    tk.Label(legend_window, text="Chart Icon Legend", fg="white", bg="#1f1f1f", font=("LCARS", 16)).pack(pady=10)

    tk.Label(legend_window, text="🟦  City 1 Temperature", bg="#1f1f1f", fg="#3399ff", font=("Courier", 12)).pack()
    tk.Label(legend_window, text="🟧  City 2 Temperature", bg="#1f1f1f", fg="#ff9933", font=("Courier", 12)).pack()
    tk.Label(legend_window, text="🟩  CSV Temperature", bg="#1f1f1f", fg="#ccff99", font=("Courier", 12)).pack()
    tk.Label(legend_window, text="🔴  Red Alert", bg="#1f1f1f", fg="#990000", font=("Courier", 12)).pack()
    