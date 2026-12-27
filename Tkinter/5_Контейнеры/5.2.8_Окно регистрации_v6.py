"""
Используя LabelFrame, выведите окно регистрации
"""

import tkinter as tk

root = tk.Tk()
root.title("👤 Регистрация пользователя")
root.geometry("400x420")

# Заголовок
header = tk.Frame(root, bg="#4A86E8")
header.pack(fill="x")

lbl_header = tk.Label(
    header,
    text="📝 Новая регистрация",
    bg="#4A86E8",
    fg="#ffffff",
    font=("Roboto", 14, "bold"),
    height=2,
)
lbl_header.pack(anchor="center")

# Блок Личная информация
pers_frame = tk.LabelFrame(
    root,
    text="🧑 Персональные данные",
    font=("Arial", 9, "bold"),
    fg="#4A86E8",
    bg="#ffffff",
    relief="flat",
)
pers_frame.pack(fill="x", padx=20, pady=(20, 10))
pers_frame.pack_propagate(False)

lbl_name = tk.Label(pers_frame, text="Имя *", font=("Arial", 8), bg="#ffffff")
lbl_name.grid(row=0, column=0, padx=10, pady=(10, 0), sticky="w")
ent_name = tk.Entry(pers_frame, width=30, relief="groove", border=2)
ent_name.grid(row=1, column=0, padx=10, pady=(0, 5))

lbl_lname = tk.Label(pers_frame, text="Фамилия *", font=("Arial", 8), bg="#ffffff")
lbl_lname.grid(row=2, column=0, padx=10, pady=(0), sticky="w")
ent_lname = tk.Entry(pers_frame, width=30, relief="groove", border=2)
ent_lname.grid(row=3, column=0, padx=10, pady=(0, 5))

# Блок Контактные данные
cont_frame = tk.LabelFrame(
    root,
    text="✉ Контактная информация",
    font=("Arial", 9, "bold"),
    fg="#4A86E8",
    bg="#ffffff",
    relief="flat",
)
cont_frame.pack(fill="x", padx=20, pady=10)
cont_frame.pack_propagate(False)

lbl_email = tk.Label(cont_frame, text="Email *", font=("Arial", 8), bg="#ffffff")
lbl_email.grid(row=0, column=0, padx=10, pady=(10, 0), sticky="w")

# переменная для отображения "example@mail.com" в поле email
email = tk.StringVar()
email.set("example@mail.com")

ent_email = tk.Entry(
    cont_frame, width=30, relief="groove", border=2, textvariable=email, fg="gray"
)
ent_email.grid(row=1, column=0, padx=10, pady=(0, 5))

lbl_tel = tk.Label(cont_frame, text="Телефон", font=("Arial", 8), bg="#ffffff")
lbl_tel.grid(row=2, column=0, padx=10, pady=(0), sticky="w")
ent_tel = tk.Entry(cont_frame, width=30, relief="groove", border=2)
ent_tel.grid(row=3, column=0, padx=10, pady=(0, 5))

save_btn = tk.Button(root, text="Сохранить", font=("Roboto", 9), height=2, width=13)
save_btn.pack(anchor="center", pady=20)


root.mainloop()
