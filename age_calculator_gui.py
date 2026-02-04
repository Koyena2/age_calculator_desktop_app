import tkinter as tk
from tkinter import messagebox
from datetime import date
from dateutil.relativedelta import relativedelta
from tkcalendar import DateEntry


# 🔥 Funny Message Engine
def get_funny_message(age):
    if age <= 5:
        return "🍼 You just arrived on Earth! Enjoy the free rides 😄"
    elif age <= 12:
        return "🎒 Homework is temporary, cartoons are forever!"
    elif age <= 20:
        return "🚀 Hey buddy, life is just starting — go explore it!"
    elif age <= 30:
        return "🔥 Welcome to adulthood... where sleeping becomes a hobby."
    elif age <= 40:
        return "💼 You now understand why your parents were always tired 😄"
    elif age <= 50:
        return "🧠 You’re not old — you’re a classic!"
    elif age <= 60:
        return "🌴 Retirement is waving at you from a distance!"
    elif age <= 70:
        return "👑 Legend status unlocked."
    elif age <= 80:
        return "🏆 You’ve seen more history than Google!"
    else:
        return "🐢 Slow and steady — still winning the race!"


# 🔥 Age Calculator
def calculate_age():
    try:
        birth_date = cal.get_date()

        if birth_date > date.today():
            messagebox.showerror("Error", "Birthdate cannot be in the future!")
            return

        today = date.today()
        age = relativedelta(today, birth_date)

        total_days = (today - birth_date).days

        next_bday = birth_date.replace(year=today.year)
        if next_bday < today:
            next_bday = next_bday.replace(year=today.year + 1)

        days_left = (next_bday - today).days

        funny_text = get_funny_message(age.years)

        result_label.config(
            text=f"🎯 AGE\n{age.years} Years | {age.months} Months | {age.days} Days\n\n"
                 f"🔥 Total Days Lived: {total_days:,}\n"
                 f"🎉 Next Birthday: {days_left} days\n\n"
                 f"{funny_text}"
        )

    except Exception:
        messagebox.showerror("Error", "Something went wrong!")


# 🔥 Window
root = tk.Tk()
root.title("Age Calculator Pro")
root.geometry("420x600")
root.configure(bg="#0f172a")
root.resizable(False, False)


# Title
title = tk.Label(
    root,
    text="AGE CALCULATOR",
    font=("Segoe UI", 20, "bold"),
    bg="#0f172a",
    fg="white"
)
title.pack(pady=15)


# Card
card = tk.Frame(root, bg="#111827")
card.pack(padx=20, pady=10, fill="both", expand=True)


# Calendar Label
tk.Label(
    card,
    text="SELECT YOUR BIRTHDATE",
    bg="#111827",
    fg="#9ca3af",
    font=("Segoe UI", 10)
).pack(pady=(30, 10))


# 🔥 Calendar Widget
cal = DateEntry(
    card,
    width=18,
    background="#22c55e",
    foreground="black",
    borderwidth=0,
    year=2000,
    date_pattern="yyyy-mm-dd",
    font=("Segoe UI", 12)
)
cal.pack(ipady=6)


# Button
calc_btn = tk.Button(
    card,
    text="Calculate Age",
    command=calculate_age,
    font=("Segoe UI", 12, "bold"),
    bg="#22c55e",
    fg="black",
    activebackground="#16a34a",
    bd=0,
    cursor="hand2"
)
calc_btn.pack(pady=25, ipadx=10, ipady=5)


# Result
result_label = tk.Label(
    card,
    text="Pick your birthdate from the calendar 📅",
    bg="#111827",
    fg="#e5e7eb",
    font=("Segoe UI", 11),
    wraplength=320,
    justify="center"
)
result_label.pack(pady=20)


root.mainloop()
