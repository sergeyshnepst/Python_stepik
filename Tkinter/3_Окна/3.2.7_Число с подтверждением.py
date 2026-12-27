"""
Задача: Напиши программу, которая загадывает случайное число от 1 до 10 (вспоминаем модуль random).

Пользователь вводит своё предположение в Entry и нажимает кнопку «Проверить».

Если угадал — showinfo с поздравлением. Если нет — showerror с подсказкой (больше/меньше).

Добавь кнопку «Выход». При её нажатии должно появиться окно подтверждения (askyesno или askokcancel) с вопросом: «Ты уверен, что хочешь выйти?». Если пользователь соглашается — программа закрывается, если нет — остаётся работать (для закрытия окна используем root.destroy())
"""

from tkinter import *
from tkinter import messagebox
from random import *

root = Tk()
root.title("Число с подтверждением")
root.geometry("300x300+200+200")

random_digit = randint(1, 10)


def check_digit():
    answer = ent.get().strip()
    if not answer:
        lbl_answer.config(text="Введите число!", fg="red")
        return

    if int(answer) == random_digit:
        messagebox.showinfo(title="УРА", message="Поздравляю Вы угадали!")
    elif int(answer) < random_digit:
        messagebox.showerror(title="Мало", message="Ваше число меньше загаданного")
    elif int(answer) > random_digit:
        messagebox.showerror(title="Много", message="Ваше число больше загаданного")


def exit():
    result = messagebox.askokcancel(title="Выход", message="Вы выходите из программы")
    if result:
        root.destroy()
    else:
        return


lbl = Label(
    root, text="Введите число от 1 до 10", font=("Arial", 10, "bold"), justify=CENTER
)
lbl.pack(pady=(20, 5))

ent = Entry(
    root,
    width=15,
    font=("Arial", 12, "bold"),
    justify=CENTER,
    bd=3,
    relief="ridge",
)
ent.pack(pady=(0, 20))

btn = Button(
    root, text="Проверить", font=("Arial", 10), justify=CENTER, command=check_digit
)
btn.pack()

lbl_answer = Label(root, font=("Arial", 12, "bold"), justify=CENTER)
lbl_answer.pack(pady=20)

btn_exit = Button(root, text="Выход", font=("Arial", 10), justify=CENTER, command=exit)
btn_exit.pack(pady=(50, 0))


root.mainloop()
