"""
Напишите программу, где будут располагаться 3 кнопки: "Информация", "Предупреждение", "Ошибка". По нажатию на каждую из них отображается соответствующее сообщение:
"""

from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("Окна сообщений")
root.geometry("300x300+200+200")


def info_box():
    messagebox.showinfo(title="Информация", message="Информационное сообщение")


def warning_box():
    messagebox.showwarning(title="Предупреждение", message="Сообщение о предупреждении")


def error_box():
    messagebox.showerror(title="Ошибка", message="Сообщение об ошибке")


btn_info = Button(root, text="Информация", pady=10, command=info_box).pack(
    pady=(30, 20)
)
btn_warning = Button(root, text="Предупреждение", pady=10, command=warning_box).pack(
    pady=30
)
btn_error = Button(root, text="Ошибка", pady=10, command=error_box).pack(pady=(20, 30))

root.mainloop()
