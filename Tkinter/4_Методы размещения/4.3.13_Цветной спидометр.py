"""
Создай программу, которая показывает текущий уровень «энергии» или «настроения» в виде разноцветной шкалы. У пользователя есть три кнопки: «Хорошо», «Нормально», «Плохо». При нажатии на кнопку цвет фона окна и большая метка меняются соответственно.
"""

import tkinter as tk

root = tk.Tk()
root.title("Мое настроение")
root.geometry("400x300")


def button(text, color, x, y):
    btn = tk.Button(
        root,
        text=text,
        font=("Arial", 12),
        bg=color,
        height=1,
        width=12,
        command=lambda: change_mood(color, text),
    )
    btn.place(x=x, y=y)


def change_mood(color, text):
    root.configure(bg=color)

    if text == "😊 Хорошо":
        lbl.config(text="Всё отлично! 😊", bg=color)
    elif text == "😐 Нормально":
        lbl.config(text="Бывает и лучше…", bg=color)
    elif text == "😞 Плохо":
        lbl.config(text="Держись! Всё наладится", bg=color)


lbl = tk.Label(root, text="Как дела?", font=("Arial", 24, "bold"))
lbl.place(anchor="center", relx=0.5, rely=0.4)

button("😊 Хорошо", "lightgreen", 10, 220)
button("😐 Нормально", "lightyellow", 140, 220)
button("😞 Плохо", "lightcoral", 270, 220)


root.mainloop()
