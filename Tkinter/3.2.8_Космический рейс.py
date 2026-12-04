"""
Ты — диспетчер космического корабля. Создай программу с одним полем ввода (количество топлива в литрах).

Кнопка «Запуск». При нажатии:

Если поле пустое → showerror «Ошибка: не введено количество топлива!».

Если введено число меньше 100 → showwarning «Предупреждение: топлива недостаточно для безопасного полёта. Запустить всё равно?» (используй askyesno). Если пользователь соглашается → showinfo «Рискованный запуск выполнен!». Если отказывается → showinfo «Запуск отменён».

Если топлива >= 100 → showinfo «Запуск успешен! Корабль в полёте».

Кнопка «Заправить». При нажатии проверяет, введено ли число, и если да, то добавляет 50 литров к текущему запасу (обновляет поле). При этом спрашивает через askokcancel: «Дозаправить 50 л?».
"""

from tkinter import *
from tkinter import messagebox
from random import *

root = Tk()
root.title("Космический рейс")
root.geometry("300x300+200+200")


def check_fuel():
    enter_gas = ent.get().strip()
    if not enter_gas:
        messagebox.showerror(
            title="Пустое значение", message="Ошибка: не введено колиство топлива"
        )
        return

    try:
        gas = int(enter_gas)
    except ValueError:
        messagebox.showerror(title="Ошибка ввода", message="Можно ввести только число")
        return

    if gas < 100:
        messagebox.showwarning(
            title="Топлива не достаточно",
            message="Предупреждение: топлива недостаточно для безопасного полёта!",
        )
        empty_gas = messagebox.askyesno(
            title="Топлива не достаточно для безопасного полета",
            message="Запустить всё равно?",
        )
        if empty_gas:
            messagebox.showinfo(
                title="Запуск выполнен", message="Рискованный запуск выполнен!"
            )
        else:
            messagebox.showinfo(title="Запуск отменен", message="Запуск отменен")

    elif gas >= 100:
        messagebox.showinfo(
            title="Запуск выполнен", message="Запуск успешен! Корабль в полете"
        )


def refuel():
    enter_gas = ent.get().strip()
    if not enter_gas:
        messagebox.showerror(
            title="Пустое значение", message="Ошибка: не введено колиство топлива"
        )
        return
    try:
        gas = int(enter_gas)
    except ValueError:
        messagebox.showerror(title="Ошибка ввода", message="Можно ввести только число")
        return

    result = messagebox.askokcancel(title="Заправка", message="Дозаправить 50л")
    if result:
        ent.delete(0, END)
        ent.insert(0, str(gas + 50))
    else:
        return


lbl = Label(
    root, text="Количество топлива в литрах", font=("Arial", 10, "bold"), justify=CENTER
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
    root,
    text="Запуск",
    font=("Arial", 10),
    fg="darkgreen",
    justify=CENTER,
    command=check_fuel,
)
btn.pack()

lbl_answer = Label(root, font=("Arial", 12, "bold"), justify=CENTER)
lbl_answer.pack(pady=20)

btn_refuel = Button(
    root, text="Заправить", font=("Arial", 10), justify=CENTER, command=refuel
)
btn_refuel.pack(pady=(20, 0))


root.mainloop()
