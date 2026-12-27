"""
Напишите программу, которая выводит кнопки для калькулятора:.
"""

import tkinter as tk

root = tk.Tk()
root.title("Калькулятор")
root.geometry("300x300")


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

root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)
root.grid_columnconfigure(2, weight=1)
root.grid_rowconfigure(0, weight=1)
root.grid_rowconfigure(1, weight=1)
root.grid_rowconfigure(2, weight=1)
root.grid_rowconfigure(3, weight=1)

root.mainloop()
