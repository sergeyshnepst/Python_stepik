"""
Создай окно 300×300. Размести в нём одну большую кнопку с текстом «Нажми меня». Кнопка должна находиться строго по центру окна и оставаться в центре при изменении размера окна. Используй pack(expand=True) (без fill или с fill=None).
"""

import tkinter as tk

root = tk.Tk()
root.title("Центрирование")
root.geometry("300x300")

btn = tk.Button(root, text='Нажми меня', font=('Arial', 16, 'bold'), height=5, width=20, bg='#ff384c').pack(expand=True, fill="none")

root.mainloop()
