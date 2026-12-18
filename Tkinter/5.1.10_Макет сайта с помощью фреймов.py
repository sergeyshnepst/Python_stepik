"""
Создай программу, которая имитирует макет веб-страницы, используя контейнеры Frame.
"""

import tkinter as tk

root = tk.Tk()
root.title("Регистрация")
root.geometry("800x600+1000+300")

# Верхний фрейм
header_frame = tk.Frame(root, height=60, bg="#7c85a3")
header_frame.pack(side="top", fill="x")
header_frame.pack_propagate(False)

ent_btn = tk.Button(
    header_frame,
    text="Вход",
    font=("Arial", 12),
    fg="white",
    height=1,
    width=10,
    bg="green",
)
ent_btn.place(x=20, y=10)

reg_btn = tk.Button(
    header_frame,
    text="Регистрация",
    font=("Arial", 12),
    fg="white",
    height=1,
    width=20,
    bg="darkblue",
)
reg_btn.place(x=150, y=10)

# Нижний фрейм
footer = tk.Frame(root, height=50, bg="#2c3e50")
footer.pack(side="bottom", fill="x")
footer.pack_propagate(False)

footer_lbl = tk.Label(
    footer,
    text="© 2025, Моя компания | email: info@mail.com | тел: +7-999-99-999-99",
    fg="white",
    font=("Arial", 10),
    bg="#2c3e50",
)
footer_lbl.pack(pady=15)

# Левый фрейм
left_frame = tk.Frame(root, width=200, bg="#f39c12")
left_frame.pack(side="left", fill="y")
left_frame.pack_propagate(False)

lbl_banner = tk.Label(
    left_frame, text="Реклама", font=("Arial", 14, "bold"), bg="#f39c12", fg="white"
).pack(pady=20)
lbl_banner = tk.Label(
    left_frame,
    text="Купи слона!\nНедорого.",
    bg="#f39c12",
    fg="white",
    font=("Arial", 11),
    justify="center",
).pack(pady=10)

# Правый фрейм
right_frame = tk.Frame(root, width=180, bg="#34495e")
right_frame.pack(side="right", fill="y")
right_frame.pack_propagate(False)


def right_btn(text):
    tk.Button(
        right_frame,
        text=text,
        fg="white",
        bg="#34495e",
        font=("Arial", 11),
        justify="center",
        command=lambda: print(text),
    ).pack(pady=15)


right_btn("Главная")
right_btn("О нас")
right_btn("Контакты")
right_btn("Портфолио")

# Центральный фрейм
center_frame = tk.Frame(root, bg="#ecf0f1")
center_frame.pack(fill="y")

tk.Label(center_frame, text="Добро пожаловать!", font=("Arial", 16), bg="#ecf0f1").pack(
    pady=20
)
tk.Label(
    center_frame,
    text="Здесь будет основной контент сайта.",
    font=("Arial", 12),
    bg="#ecf0f1",
).pack(pady=10)


root.mainloop()
