"""
Создай игру, где нужно найти спрятанного кота среди нескольких окон.

Требования:
1. Главное окно с заголовком "Найди кота!" и кнопкой "Начать игру"
2. При нажатии "Начать игру" открывается 5 дополнительных окон
3. Все окна выглядят одинаково (одинаковый размер, цвет, одна кнопка "Посмотреть здесь")
4. В одном случайном окне (вместо кнопки) должна быть картинка кота (можно использовать эмодди 🐱 или текстовую метку "Кот!")
5. При нажатии на кнопку "Посмотреть здесь" в пустом окне, оно закрывается
6. При нахождении кота появляется победное сообщение в главном окне: "Поздравляем! Вы нашли кота за X попыток!"
7. В главном окне должен быть счётчик попыток

Дополнительные сложности:
- Окна должны появляться в случайных местах экрана
- Каждое окно должно иметь случайный цвет из списка: ["lightblue", "lightgreen", "lightyellow", "lightpink", "lavender"]
- После игры должна быть возможность начать заново
"""

from tkinter import *
from tkinter import messagebox
from random import *

root = Tk()
root.title("Найди кота")
root.geometry("300x200")
cat_window = None
counter = 0
windows = []
colors = ["lightblue", "lightgreen", "lightyellow", "lightpink", "lavender"]


def check_window(wndw):
    global counter, cat_window, windows
    counter += 1
    lbl.config(text=f"Попыток: {counter}")

    if wndw == cat_window:
        messagebox.showinfo(
                     "Победа!",
                     f"Поздравляем! Вы нашли кота за {counter + 1} попыток!"
                 )
        # Закрываем все окна, кроме главного
        for w in windows:
            w.destroy()
        windows.clear()
        cat_window = None

    else:
        wndw.destroy()

def start_game():
    counter = 0
    global cat_window
    cat_window = None
    lbl.config(text=f"Попыток: {counter}")

# Закрываем старые оставшиеся окна
    for wndw in windows:
        wndw.destroy()
    windows.clear()

    cat_window_index = randint(0, 4)

    # Случайное положение окна
    x = randint(100, 500)
    y = randint(100, 500)


    for i in range(5):
        new_wndw = Toplevel(root)
        new_wndw.geometry(f"200x150+{x}+{y}")
        new_wndw.title(f"Окно {(i + 1)}")

        # Случайный выбор цвета окна
        color = choice(colors)
        new_wndw.config(bg=color)

        # Случайное положение окна
        x = randint(100, 500)
        y = randint(100, 500)


        if i == cat_window_index:
            cat_window = new_wndw
            cat_label = Label(
                    new_wndw,
                    text="🐱 Кот!",
                    font=("Arial", 14, "bold"),
                    bg=color
                )
            cat_label.pack(expand=True)

        else:
            check_btn = Button(
                 new_wndw,
                 text="Посмотри здесь",
                 command=lambda: check_window(new_wndw)
            )
            check_btn.pack()

        windows.append(new_wndw)


btn_start = Button(root, text="Начать игру", height=2, width=10, command=start_game)
btn_start.pack(pady=10)

lbl = Label(root, text=f"Попыток: {counter}")

lbl.pack(pady=20)


root.mainloop()
