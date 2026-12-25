"""
Создай программу, которая рисует на экране забавного робота из виджетов. Используй метод place() для точного размещения всех деталей.
"""

import tkinter as tk

root = tk.Tk()
root.title("Мой робот")
root.geometry("400x400")
root.configure(bg="#F0F0F0")
pixel = tk.PhotoImage(width=1, height=1)

head = tk.Label(root, bg="grey", text="i-i", image=pixel, width=150, height=150)
head.place(x=120, y=80)

eye_l = tk.Label(root, bg="black", text="●", font=("Arial", 20), width=2, height=1)
eye_l.place(x=130, y=100)
eye_r = tk.Label(root, bg="black", text="●", font=("Arial", 20), width=2, height=1)
eye_r.place(x=225, y=100)

mouth = tk.Label(root, bg="black", text="◡", font=("Arial", 24), width=4, height=1)
mouth.place(anchor="center", relx=0.5, rely=0.5)

antenna = tk.Label(root, bg="black", text="|", font=("Arial", 24), width=1, height=2)
antenna.place(x=185, y=8)

ant_point = tk.Label(root, bg="red", text="●", font=("Arial", 12), width=2)
ant_point.place(x=185, y=7)

power_on = tk.Button(
    root, bg="red", text="Выключить", font=("Arial", 12), width=10, height=2
)
power_on.place(x=400, y=20, anchor="ne")

power_off = tk.Button(
    root, bg="green", text="Включить", font=("Arial", 12), width=10, height=2
)
power_off.place(x=0, y=380, anchor="sw")

root.mainloop()
