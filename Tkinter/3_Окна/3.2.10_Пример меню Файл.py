from tkinter import *
from tkinter import filedialog

def open_file():
    # Открываем диалог выбора файла
    file_path = filedialog.askopenfilename(
        title="Открыть файл",
        filetypes=(("Текстовые документы", "*.txt"), ("Все файлы", "*.*"))
    )
    # Если пользователь ничего не выбрал — выходим
    if not file_path:
        return
    # Очищаем поле Text
    text_area.delete(1.0, END)
    # Читаем файл и вставляем содержимое
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    text_area.insert(1.0, content)

def save_file():
    file_path = filedialog.asksaveasfilename(
        title="Сохранить файл",
        defaultextension=".txt",
        filetypes=(("Текстовые документы", "*.txt"), ("Все файлы", "*.*"))
    )
    if not file_path:
        return
    text = text_area.get(1.0, END)
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(text)

        

root = Tk()
root.title("Текстовый редактор")
root.geometry("500x400")

# ---- Меню ----
main_menu = Menu(root)
file_menu = Menu(main_menu, tearoff=0)
file_menu.add_command(label="Открыть", command=open_file)
file_menu.add_command(label="Сохранить", command=save_file)
main_menu.add_cascade(label="Файл", menu=file_menu)
root.config(menu=main_menu)

# ---- Текстовое поле ----
text_area = Text(root, wrap=WORD, font=("Arial", 12))
text_area.pack(fill=BOTH, expand=True)

root.mainloop()
