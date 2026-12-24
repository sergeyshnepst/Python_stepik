"""
Используя LabelFrame, выведите окно регистрации
"""

import tkinter as tk

root = tk.Tk()
root.title("Окно регистрации")
root.geometry("300x120")

lbl_frame = tk.LabelFrame(
    root, text="Имя и фамилия пользователя", font=("Arial", 9), relief="ridge"
)
lbl_frame.pack(anchor="center")

lbl_name = tk.Label(lbl_frame, text="Имя", font=("Arial", 9))
lbl_name.pack()
ent_name = tk.Entry(lbl_frame, width=22)
ent_name.pack()

lbl_lname = tk.Label(lbl_frame, text="Фамилия", font=("Arial", 9))
lbl_lname.pack()
ent_lname = tk.Entry(lbl_frame, width=22)
ent_lname.pack()

root.mainloop()
