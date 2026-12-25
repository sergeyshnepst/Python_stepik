"""
Используя фреймы, создайте форму регистрации с:
- Верхним фреймом для заголовка "Регистрация"
- Центральным фреймом с полями: Имя, Email, Пароль
- Нижним фреймом с кнопками "Зарегистрироваться" и "Отмена"
"""

import tkinter as tk

root = tk.Tk()
root.title("Регистрация")
root.geometry("400x300+1000+300")

frame_1 = tk.Frame(root, height=50, bg="#7c85a3")
frame_1.pack(fill="x")

h_label = tk.Label(
    frame_1, text="Регистрация", bg="#7c85a3", fg="white", font=("Arial", 20, "bold")
)
h_label.pack(anchor="center")

frame_2 = tk.Frame(root, height=200, bg="#bec8e7")
frame_2.pack(fill="x")

name_lbl = tk.Label(frame_2, text="Имя:", bg="#bec8e7", justify="right", width=12)
name_lbl.place(x=35, y=40)

name_ent = tk.Entry(frame_2)
name_ent.place(x=110, y=40, width=210)

email_lbl = tk.Label(frame_2, text="Email:", bg="#bec8e7", justify="right", width=12)
email_lbl.place(x=35, y=70)

email_ent = tk.Entry(frame_2)
email_ent.place(x=110, y=70, width=210)

pass_lbl = tk.Label(frame_2, text="Пароль:", bg="#bec8e7", justify="right", width=12)
pass_lbl.place(x=30, y=100)

pass_ent = tk.Entry(frame_2)
pass_ent.place(x=110, y=100, width=210)

frame_3 = tk.Frame(root, height=80, bg="#7d7f87")
frame_3.pack(fill="x")

reg_btn = tk.Button(
    frame_3, text="Зарегистрироваться", fg="white", height=2, width=30, bg="green"
)
reg_btn.place(x=25, y=10)

cncl_btn = tk.Button(
    frame_3, text="Отмена", fg="white", height=2, width=12, bg="#DF2D2D"
)
cncl_btn.place(x=270, y=10)


root.mainloop()
