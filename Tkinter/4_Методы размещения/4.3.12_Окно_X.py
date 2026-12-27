import tkinter as tk

root = tk.Tk()
root.title("Окно X")
root.geometry("325x300")


def button(text, color, x, y):
    btn = tk.Button(root, text=text, font=("Arial", 14), bg=color, height=2, width=5)
    btn.place(x=x, y=y)


button("1", "blue", 0, 0)
button("2", "green", 65, 60)
button("3", "red", 130, 120)
button("4", "yellow", 195, 180)
button("5", "orange", 260, 240)
button('6', 'brown', 0, 240)
button('7', 'purple', 65, 180)
button('8', 'grey', 195, 60)
button('9', 'lightpink', 260, 0)


root.mainloop()
