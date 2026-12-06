"""
Создай программу, в которой четыре метки с названиями «Север», «Юг», «Запад», «Восток» будут расположены в окне так, как они находятся на карте (Север – сверху, Юг – снизу, Запад – слева, Восток – справа). Используй менеджер pack() с параметром side.
"""

import tkinter as Tk

root = Tk.Tk()
root.title("Стороны света")
root.geometry("300x200")

lbl_north = Tk.Label(
    root, text="Север", bg="lightblue", font=("Arial", 12, "bold")
).pack(padx=10, pady=10, side="top")
lbl_south = Tk.Label(root, text="Юг", bg="green", font=("Arial", 12, "bold")).pack(
    padx=10, pady=10, side="bottom"
)
lbl_west = Tk.Label(root, text="Запад", bg="yellow", font=("Arial", 12, "bold")).pack(
    padx=10, pady=10, side="left"
)
lbl_east = Tk.Label(root, text="Восток", bg="red", font=("Arial", 12, "bold")).pack(
    padx=10, pady=10, side="right"
)


root.mainloop()
