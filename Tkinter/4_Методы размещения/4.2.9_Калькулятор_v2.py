"""
Напишите программу, которая выводит кнопки для калькулятора:.
Примечание 1. Необходимо использовать метод  размещения grid()

Примечание 2. Решите задачу через чикл for()

Примечание 3. Используйте 2 счётчика для столбцов и для строк вывода кнопок
"""

import tkinter as tk

root = tk.Tk()
root.title("Калькулятор v2")
root.geometry("300x300")

for column in range(3):
    root.grid_columnconfigure(column, weight=1)
for row in range(3):
    root.grid_rowconfigure(row, weight=1)


def create_button(text, row, col):
    btn = tk.Button(root, text=text, width=5, height=2, font=("Arial", 14))
    btn.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")
    return btn


create_button(1, 2, 0)
create_button(2, 2, 1)
create_button(3, 2, 2)
create_button(4, 1, 0)
create_button(5, 1, 1)
create_button(6, 1, 2)
create_button(7, 0, 0)
create_button(8, 0, 1)
create_button(9, 0, 2)
create_button(0, 3, 1)

root.mainloop()
