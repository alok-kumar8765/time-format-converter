import tkinter as tk
from tkinter import messagebox

# Convert 12-hour to 24-hour
def convert_12_to_24():
    try:
        time_input = entry_time.get().strip().split()

        if len(time_input) != 2:
            raise ValueError

        time_part = time_input[0].split(":")
        period = time_input[1].upper()

        hour = int(time_part[0])
        minute = int(time_part[1])

        if period == "PM":
            if hour != 12:
                hour += 12
        elif period == "AM":
            if hour == 12:
                hour = 0
        else:
            raise ValueError

        if hour < 0 or hour > 23 or minute < 0 or minute > 59:
            raise ValueError

        result_label.config(text=f"24-Hour Format: {hour:02d}:{minute:02d}")

    except:
        messagebox.showerror("Error", "Invalid input! Example: 02:30 PM")


# Convert 24-hour to 12-hour
def convert_24_to_12():
    try:
        time_input = entry_time.get().strip().split(":")
        hour = int(time_input[0])
        minute = int(time_input[1])

        if hour < 0 or hour > 23 or minute < 0 or minute > 59:
            raise ValueError

        if hour >= 12:
            period = "PM"
            if hour > 12:
                hour -= 12
        else:
            period = "AM"
            if hour == 0:
                hour = 12

        result_label.config(text=f"12-Hour Format: {hour:02d}:{minute:02d} {period}")

    except:
        messagebox.showerror("Error", "Invalid input! Example: 14:30")


# GUI Window
root = tk.Tk()
root.title("Time Converter")
root.geometry("400x250")
root.resizable(False, False)

title = tk.Label(root, text="Time Format Converter", font=("Arial", 16, "bold"))
title.pack(pady=10)

instruction = tk.Label(
    root,
    text="Enter Time\nExample: 02:30 PM or 14:30",
    font=("Arial", 10)
)
instruction.pack()

entry_time = tk.Entry(root, font=("Arial", 12), justify="center")
entry_time.pack(pady=10)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

btn1 = tk.Button(
    btn_frame,
    text="12 Hour → 24 Hour",
    command=convert_12_to_24,
    width=15
)
btn1.grid(row=0, column=0, padx=5)

btn2 = tk.Button(
    btn_frame,
    text="24 Hour → 12 Hour",
    command=convert_24_to_12,
    width=15
)
btn2.grid(row=0, column=1, padx=5)

result_label = tk.Label(root, text="Result will appear here", font=("Arial", 12))
result_label.pack(pady=15)

root.mainloop()
