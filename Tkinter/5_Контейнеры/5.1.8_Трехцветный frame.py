"""
Создайте окно с тремя фреймами разных цветов (белый, синий, красный), размещёнными вертикально. Каждый фрейм должен иметь высоту 100 пикселей и занимать всю ширину окна.
"""

import tkinter as tk

root = tk.Tk()
root.title("Создание цветных фреймов")
root.geometry("400x300")

white_frame = tk.Frame(root, height=100, bg="white")
white_frame.pack(fill="x", expand=True)

blue_frame = tk.Frame(root, height=100, bg="blue")
blue_frame.pack(fill="x", expand=True)

red_frame = tk.Frame(root, height=100, bg="red")
red_frame.pack(fill="x", expand=True)

root.mainloop()
