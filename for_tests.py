from tkinter import *

# Создаём главное окно
root = Tk()
root.title("Моя первая программа с меню")
root.geometry("500x400")

# Создаём главное меню (прикрепляем к окну)
main_menu = Menu(root, tearoff=0)
root.config(menu=main_menu)

# Создаём элементы главного меню
main_menu.add_cascade(label="File")
main_menu.add_cascade(label="Options")
main_menu.add_cascade(label="Help")

# Запускаем программу
root.mainloop()
