"""
Создай интерфейс программы для входа в систему, используя метод размещения place()
"""

import tkinter as tk

root = tk.Tk()
root.title("Авторизация")
root.geometry("300x120")

login_lbl = tk.Label(root, text="Login:")
login_lbl.place(x=10, y=10)
login_ent = tk.Entry(root)
login_ent.place(x=100, y=10, width=190)

pass_lbl = tk.Label(root, text="Password:")
pass_lbl.place(x=10, y=40)
pass_ent = tk.Entry(root)
pass_ent.place(x=100, y=40, width=190)

ent_btn = tk.Button(root, text="Вход")
ent_btn.place(x=10, y=80, width=60)
reg_btn = tk.Button(root, text="Регистрация")
reg_btn.place(x=80, y=80, width=100)
frg_btn = tk.Button(root, text="Забыли пароль?")
frg_btn.place(x=190, y=80, width=100)


root.mainloop()
