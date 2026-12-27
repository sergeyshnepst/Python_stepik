"""
Создать простой дневник, где можно отмечать настроение смайликами.
"""

import tkinter as tk

root = tk.Tk()
root.title("Мой дневник")
root.geometry("540x420")

# Заголовок
header = tk.Label(root, text='Мой личный дневник', fg="#9a6ffd", font=('Arial', 14, 'bold'))
header.pack(pady=10)

# Виджет записи
text_widget = tk.Text(root, width=50, height=15, bg="#f7f7f7")
text_widget.pack()
text_widget.insert('1.0', "Запись на сегодня:") # шаблон для отображения "Запись на сегодня:" в поле text
text_widget.config(fg='black')

# Кнопки настроения
def add_mood(emoji):
    text_widget.insert('end', emoji)
    text_widget.see("end")


moods = {
    "😊": ("Хорошо", "#7EAC80"),
    "😐": ("Нормально", "#FADDAF"), 
    "😢": ("Грустно", "#91C1EB"),
    "😡": ("Злой", "#E4A1A0"), 
    "🎉": ("Праздник", "#F7D336")
}

for emoji, (label, color) in moods.items():
    tk.Button(root, text=f"{emoji}\n{label}", bg=color, activebackground=color, relief='raised', font=("Arial", 11, 'bold'), width=10, command=lambda e=emoji: add_mood(e)).pack(side="left", padx=4)

root.mainloop()
