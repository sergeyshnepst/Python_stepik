"""
Создай программу, в которой четыре метки с названиями «Север», «Юг», «Запад», «Восток» будут расположены в окне так, как они находятся на карте (Север – сверху, Юг – снизу, Запад – слева, Восток – справа). Используй менеджер pack() с параметром side.
"""
import tkinter as Tk

root = Tk.Tk()
root.title("Стороны света")
root.geometry("300x200")

lbl_north = Tk.Label(root, text="Север").pack()
lbl_south = Tk.Label(root, text='Юг').pack()
lbl_west = Tk.Label

root.mainloop()
