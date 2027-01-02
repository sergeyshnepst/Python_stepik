"""Создать простое меню для выбора ингредиентов бутерброда.
"""

import tkinter as tk

root = tk.Tk()
root.title("Бутерброд")
root.geometry("400x300")

# Выбор ингредиента
def ingredient(text):
    text_widget.insert('end', f'Вы выбрали: {text}\n')
    text_widget.config()

# Команда "Готово" - Очищение текстового поля
def complete():
    text_widget.delete('1.0', 'end')

# Заголовок
header = tk.Label(root, text='БУТЕРБРОД', font=('Arial', 16, 'bold'))
header.pack(anchor='center', pady=(10,20))

# Виджет текста
text_widget = tk.Text(root, bg="#f7f7f7", wrap='word', height=10)
text_widget.pack(fill='x', padx=20)

# Кнопка "Готово"
btn = tk.Button(root, text='Готово', bg="#5da0ec", command=complete)
btn.pack(pady=20)

# Меню
main_menu = tk.Menu(root, tearoff=0)
root.config(menu=main_menu)

# Меню "Хлеб"
bread_menu = tk.Menu(main_menu, tearoff=0)
main_menu.add_cascade(label="Хлеб", menu=bread_menu)
bread_menu.add_command(label='Белый', command=lambda: ingredient('Белый'))
bread_menu.add_command(label='Цельнозерновой', command=lambda: ingredient('Цельнозерновой'))
bread_menu.add_command(label='Без глютена', command=lambda: ingredient('Без глютена'))

# Меню "Начинка"
topping_menu = tk.Menu(main_menu, tearoff=0)
main_menu.add_cascade(label="Начинка", menu=topping_menu)
topping_menu.add_command(label='Сыр', command=lambda: ingredient('Сыр'))
topping_menu.add_command(label='Ветчина', command=lambda: ingredient('Ветчина'))
topping_menu.add_command(label='Курица', command=lambda: ingredient('Курица'))
topping_menu.add_separator()
topping_menu.add_command(label='Овощи', command=lambda: ingredient('Овощи'))

# Меню "Соус"
sauce_menu = tk.Menu(main_menu, tearoff=0)
main_menu.add_cascade(label="Соус", menu=sauce_menu)
sauce_menu.add_command(label='Кетчуп', command=lambda: ingredient('Кетчуп'))
sauce_menu.add_command(label='Майонез', command=lambda: ingredient('Майонез'))
sauce_menu.add_command(label='Горчица', command=lambda: ingredient('Горчица'))


root.mainloop()