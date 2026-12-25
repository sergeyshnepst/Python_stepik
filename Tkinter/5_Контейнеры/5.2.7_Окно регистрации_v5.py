"""
Используя LabelFrame, выведите окно регистрации
"""

import tkinter as tk

root = tk.Tk()
root.title("Форма регистрации")
root.geometry("400x350")

# Блок Личная информация
pers_frame = tk.LabelFrame(
    root, text="Личная информация", font=("Arial", 9), relief="ridge"
)
pers_frame.pack(fill="x", padx=20, pady=10)
pers_frame.pack_propagate(False)

lbl_name = tk.Label(pers_frame, text="Имя", font=("Arial", 9))
lbl_name.grid(row=0, column=0, padx=10, pady=(10, 5), sticky="w")
ent_name = tk.Entry(pers_frame, width=25)
ent_name.grid(row=0, column=1, padx=10, pady=(10, 5))

lbl_lname = tk.Label(pers_frame, text="Фамилия", font=("Arial", 9))
lbl_lname.grid(row=1, column=0, padx=10, pady=(5, 10), sticky="w")
ent_lname = tk.Entry(pers_frame, width=25)
ent_lname.grid(row=1, column=1, padx=10, pady=(5, 10))


# Блок Контактные данные
cont_frame = tk.LabelFrame(
    root, text="Контактные данные", font=("Arial", 9), relief="ridge"
)
cont_frame.pack(fill="x", padx=20, pady=10)
cont_frame.pack_propagate(False)

lbl_email = tk.Label(cont_frame, text="Email", font=("Arial", 9))
lbl_email.grid(row=0, column=0, padx=10, pady=(10, 5), sticky="w")
ent_email = tk.Entry(cont_frame, width=25)
ent_email.grid(row=0, column=1, padx=10, pady=(10, 5))

lbl_city = tk.Label(cont_frame, text="Город", font=("Arial", 9))
lbl_city.grid(row=1, column=0, padx=10, pady=(5, 10), sticky="w")
ent_city = tk.Entry(cont_frame, width=25)
ent_city.grid(row=1, column=1, padx=10, pady=(5, 10))

save_btn = tk.Button(root, text="Сохранить")
save_btn.pack(anchor="center", pady=20)


root.mainloop()
