import tkinter as tk

root = tk.Tk()
root.title("Окно регистрации")
root.geometry("300x120")

login_lbl = tk.Label(root, text="Login:")
login_lbl.grid(row=0, column=0, padx=10, pady=5, sticky="w")
login_ent = tk.Entry(root)
login_ent.grid(row=0, column=1, columnspan=2, padx=10, pady=5, sticky="ew")

pass_lbl = tk.Label(root, text="Password:")
pass_lbl.grid(row=1, column=0, padx=10, pady=5, sticky="w")
pass_ent = tk.Entry(root)
pass_ent.grid(row=1, column=1, columnspan=2, padx=10, pady=5, sticky="ew")

ent_btn = tk.Button(root, text="Вход")
ent_btn.grid(row=2, column=0, padx=10, pady=5, sticky="nsew")
reg_btn = tk.Button(root, text="Регистрация")
reg_btn.grid(row=2, column=1, padx=10, pady=5, sticky="nsew")
frg_btn = tk.Button(root, text="Забыли пароль?")
frg_btn.grid(row=2, column=2, padx=10, pady=5, sticky="nsew")


root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=2)
for row in range(3):
    root.grid_rowconfigure(row, weight=1)

root.mainloop()
