"""
Создай окно 500×400. Добавь в него синюю метку (Label) с текстом «Я растягиваюсь по горизонтали». Задай ей фон "blue", цвет текста "white", высоту 3 (строки). Используя pack(fill=X), сделай так, чтобы метка занимала всю доступную ширину окна.
"""

import tkinter as Tk

root = Tk.Tk()
root.title("Синяя полоса")
root.geometry("500x400")

blue_lbl = Tk.Label(
    root,
    text="Я растягиваюсь по горизонтали",
    bg="blue",
    fg="white",
    height=3,
    font=("Arial", 12),
).pack(fill="x", pady=(5, 10))

green_lbl = Tk.Label(
    root,
    text="Я растягиваюсь по вертикали",
    bg="green",
    fg="white",
    height=3,
    font=("Arial", 12),
).pack(fill="y", side="left", padx=(5, 10))

red_lbl = Tk.Label(
    root,
    text="Я занимаю все оставшееся место",
    bg="red",
    fg="white",
    font=("Arial", 12),
).pack(fill="both", expand=True, padx=(10, 5))

root.mainloop()
