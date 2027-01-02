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
for item in ['Белый', 'Цельнозерновой', 'Без глютена']:
    bread_menu.add_command(label=item, command=lambda text=item: ingredient(text))

# Меню "Начинка"
topping_menu = tk.Menu(main_menu, tearoff=0)
main_menu.add_cascade(label="Начинка", menu=topping_menu)
for item in ['Сыр', 'Ветчина', 'Курица', 'Овощи']:
    topping_menu.add_command(label=item, command=lambda text=item: ingredient(text))

# Меню "Соус"
sauce_menu = tk.Menu(main_menu, tearoff=0)
main_menu.add_cascade(label="Соус", menu=sauce_menu)
for item in ['Кетчуп', 'Майонез', 'Горчица']:
    topping_menu.add_command(label=item, command=lambda text=item: ingredient(text))


root.mainloop()