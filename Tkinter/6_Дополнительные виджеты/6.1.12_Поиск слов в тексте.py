"""
Создать программу для поиска и подсветки слов в тексте.
"""

import tkinter as tk

root = tk.Tk()
root.title("Поиск слов")
root.geometry("540x420")

# Заголовок
header = tk.Label(root, text='Поиск слов в тексте', fg="#9a6ffd", font=('Arial', 14, 'bold'))
header.pack(pady=10)

# Виджет поиска
find = tk.Frame(root)
find.pack(anchor='w', padx=30)
find.pack_propagate(False)

find_lbl = tk.Label(find, text='🔍', font=('Arial', 14))
find_lbl.grid(row=0, column=0, pady=5)

find_widget = tk.Entry(find, width=40, bg="#f7f7f7")
find_widget.grid(row=0, column=1, padx=10)

# вывод статуса
status = tk.Label(root, text="", fg="red")
status.pack(anchor="w", padx=30)

# Убираем старую подсветку
def remove_text():
    text_widget.tag_remove("highlight", "1.0", tk.END)
    status.config(text='')

# Функция подсветки всех вхождений слова
def find_text():
    search_term = find_widget.get().strip()
    if not search_term:
        status.config(text="Введите слово для поиска")
        return
  
    # Убираем старую подсветку перед новым поиском
    remove_text()

    # Подсветка найденного текста
    count = 0
    pos = "1.0"
    while True:
        match = text_widget.search(search_term, pos, tk.END, nocase=True)
        if not match:
            break
        text_widget.tag_add("highlight", match, f"{match}+{len(search_term)}c")
        pos = f"{match}+{len(search_term)}c"  # сдвигаем курсор за найденное слово
        count += 1

    if count:
        status.config(text=f"Найдено совпадений: {count}")
    else:
        status.config(text="Ничего не найдено")

# Кнопка поиска
find_btn = tk.Button(
    find,
    text='Найти',
    width=10,
    bg='#ffcc00',
    activebackground='red',
    command=find_text
    )
find_btn.grid(row=0, column=2, padx=5)

# Кнопка очистки
remove_btn = tk.Button(
    find,
    text='Очистить',
    width=10,
    bg="#ff5e00",
    activebackground='red',
    command=remove_text
    )
remove_btn.grid(row=0, column=3, padx=5)

# Виджет текста
text_widget = tk.Text(root, width=50, height=10, bg="#f7f7f7", wrap='word')
text_widget.pack(fill='x', padx=30)
text_widget.insert('1.0', "Далеко-далеко за словесными горами в стране гласных и согласных живут рыбные тексты. Вдали от всех живут они в буквенных домах на берегу Семантика большого языкового океана. Маленький ручеек Даль журчит по всей стране и обеспечивает ее всеми необходимыми правилами. Эта парадигматическая страна, в которой жаренные члены предложения залетают прямо в рот. Даже всемогущая пунктуация не имеет власти над рыбными текстами, ведущими безорфографичный образ жизни.")

# Настройка тега
text_widget.tag_config("highlight", background="yellow")

root.mainloop()