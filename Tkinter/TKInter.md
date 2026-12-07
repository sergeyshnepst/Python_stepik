## Поключение библиотеки
```
from tkinter import *
```
## Создание главного окна
```
root = Tk()         #возможно так же называть window или app
root.mainloop()     # запускает главный цикл событий для оборажения главного окна, постоянно слушает действия пользователя
root.title()        # заголовок окна
```
### Добавление иконки 
*Иконка долна быть только в формате .ico*\
Если формат другой воспользуйся ***'Преобразование иконки из формата png в ico.py'***\

**Вариант 1:**\
Если файл с иконкой находится в корневой папке приложения, то в параметрах мы можем указать только его название вместе с расширением:
```
root.iconbitmap("иконка python.ico")
```
**Вариант 2:**\
Если файл с иконкой находится не в корневой папке приложения, то в параметрах через default  указываем к нему путь:
```
root.iconbitmap(r"C:\Users\user\Pictures\иконка python.ico")
```

### Установка размера окна
```
root.geometry("300x250")

# Чтобы изменить положение нашего окна, нужно передать необходимые значения также в метод geometry():
root.geometry("350x300+600+250") # "Ширина x Высота + координатаX + координатаY"

# чтобы получить размеры и позицию текущего окна
root.update_idletasks()
print(root.geometry())

# фиксированный размер окна
root.resizable(False, False) # изменение по оси X, изменение по оси Y (True или False)
```
## Лейбл **Label**
```python
label = Label(root, text="Первая строка\nВторая строка\nТретья",
    bg="lightgray",                         # Цвет фона метки
    fg="darkblue",                          # Цвет текста метки
    font=("Comic Sans MS", 12, "bold"),     # Шрифт и размер текста на кнопке
    justify=LEFT,                           # выравнивание строк по левому краю (CENTER, RIGHT)
    width=30,
    height=4,                               
    anchor=NW,
    relief="ridge",
    padx=10,                                # Дополнительные отступы слева и справа от текста
    pady=5)                                 # Дополнительные отступы над и под текстом
label.pack() # метод для размещения на экране

anchor      # Размещение текста на метке
            N - север (сверху), S - юг (снизу), W - запад (слева), E - восток (справа)
            Также: NE, NW, SE, SW
bd          # Ширина границы в пикселях (по умолчанию 2)
cursor      # Курсор при наведении мышки на метку (https://metanit.com/python/tkinter/6.3.php)
heigh       # Высота метки в текстовых строках (для текстовых меток). В пикселях (для изображений)
width       # Ширина кнопки в текстовых строках (для текстовых кнопок). В пикселях (для изображений)
image       # Изображение, которое будет отображаться на метке
relief      # Граница (обводка) метки
            GROOVE - тонкая граница
            SUNKEN - впалая кнопка
            RAISED - выпуклая кнопка
            RIDGE - рельефная граница
            FLAT - отсутствие границы
text        # Текст на метке
underline   # Указывается та буква, которую необходимо подчеркнуть (начиная с 0)

```

### Добавление картинки
```
img = PhotoImage(file="python.gif")   # загружаем картинку
label_img = Label(root, image=img)    # создаём метку с картинкой
label_img.pack()
```

**Если хочешь использовать PNG или JPG — нужна библиотека Pillow:**
```
pip install Pillow
```  
```python            
from PIL import Image, ImageTk
img = Image.open("python.png")
img = img.resize((100, 100))          # меняем размер
photo = ImageTk.PhotoImage(img)
label_img = Label(root, image=photo)
label_img.pack()
```

### Способы настройки виджетов
```python
# Способ 1. Через конструктор (при создании)
l = Label(root, text="Текст", width=20, height=5)

# Способ 2. Через методы config() или configure() # синонимы
l = Label(root, text="Текст")
l.config(width=20, height=5) # Можно менять сразу несколько опций.

# Способ 3. Как у словаря (через ключи)
l = Label(root, text="Текст")
l["text"] = "Новый текст"
```

## Кнопки **Button** - основные методы
 - **config(option=value, ...)** или **configure(option=value, ...)**\
Изменяет один или несколько параметров кнопки (текст, цвет, команду и т.д.)
    ```
    btn.config(text="Новый текст", bg="red")
    ```

 - **cget(option)**\
Возвращает текущее значение указанного параметра
    ```
    current_text = btn.cget("text")
    print(current_text)
    ```
                
 - **invoke()**\
Имитирует нажатие на кнопку. Выполняется функция, указанная в параметре command, как если бы пользователь реально кликнул по кнопке
    ```
    btn.invoke()  # программно "нажимает" кнопку
    ```     

 - **flash()**\
Заставляет кнопку кратковременно мигнуть (переключиться между обычным и активным состоянием). Полезно для привлечения внимания
    ```
    btn.flash()
    ```
                  
 - **bind(sequence, func)**\
Привязывает функцию к определённому событию (например, клик мыши, наведение, нажатие клавиши). Это позволяет реагировать на любые действия пользователя, не только на обычный клик
    ```
    btn.bind("<Enter>", lambda e: print("Мышь вошла"))
    btn.bind("<Leave>", lambda e: print("Мышь ушла"))
    ```
                  
 - **unbind(sequence)**\
Удаляет привязку события, ранее установленную через bind().
    ```
    btn.unbind("<Enter>")
    ```

 - **focus_set()**\
Передаёт фокус ввода на эту кнопку. После этого можно, например, нажать её клавишей пробел или Enter (если кнопка в фокусе)
    ```
    btn.focus_set()
    ```
                  
 - **destroy()**\
Полностью удаляет кнопку из окна. После этого виджет больше не существует
    ```
    btn.destroy()
    ```
                  
 - **pack(), grid(), place()**\
Размещают кнопку в окне с помощью одного из трёх менеджеров геометрии. Хотя это чаще называют методами размещения, технически это тоже методы виджета.
    ```
    btn.pack(side=LEFT, padx=10)
    ```

### Параметры Button
- **text**\
Текст на кнопке. Определяет, какой текст будет отображаться на кнопке
    ```
    btn = Button(window, text="Нажми меня!")  # 📝 Будет "Нажми меня!"
    ```
                  
- **command**\
Команда при нажатии. Функция, которая выполняется при клике на кнопку
    ```
    def сказать_привет():
        print("Привет!")

    btn = Button(window, text="Поздороваться", command=сказать_привет)
    ```
                  
- **bg** или **background**\
Цвет фона. Устанавливает цвет фона кнопки
    ```
    btn = Button(window, text="Кнопка", bg="lightblue")  # 🎨 Голубой фон
    # или
    btn = Button(window, text="Кнопка", background="#FF5733")  # 🎨 Оранжевый HEX
    ```
                  
- **fg** или **foreground**\
Цвет текста. Устанавливает цвет текста на кнопке
    ```
    btn = Button(window, text="Кнопка", fg="red")  # 🔴 Красный текст
    ```
                  
- **font**\
Шрифт текста. Определяет шрифт, размер и стиль текста
    ```
    btn = Button(window, text="Кнопка", font=("Arial", 14))  # 🔤 Arial, размер 14
    btn2 = Button(window, text="Жирная", font=("Comic Sans MS", 16, "bold"))  # 🔤 Жирный
    ```
                  
- **width**\
Ширина кнопки. Ширина в символах (не в пикселях!)
    ```
    btn = Button(window, text="OK", width=10)  # 📏 Ширина 10 символов
    ```
                  
- **height**\
Высота кнопки. Высота в строках текста
    ```
    btn = Button(window, text="OK", height=3)  # 📏 Высота 3 строки
    ```
                  
- **state**\
Состояние кнопки. Определяет, можно ли нажимать кнопку
    ```
    btn = Button(window, text="Активная", state="normal")   # ✅ Можно нажимать
    btn2 = Button(window, text="Неактивная", state="disabled")  # ❌ Нельзя нажимать
    ```
                  
- **relief**\
Стиль рамки. Определяет, как выглядит рамка кнопки
    ```
    btn = Button(window, text="Выпуклая", relief="raised")    # 🆙 Выпуклая
    btn2 = Button(window, text="Вогнутая", relief="sunken")   # ⬇️ Вогнутая
    btn3 = Button(window, text="Плоская", relief="flat")      # 📄 Плоская
    ```
                  
- **borderwidth** или **bd**\
Толщина рамки. Определяет толщину рамки в пикселях
    ```
    btn = Button(window, text="Толстая", borderwidth=5)  # 🖼️ Толстая рамка
    # или короче
    btn = Button(window, text="Толстая", bd=5)  # 🖼️ То же самое
    ```
                  
- **padx**\
Горизонтальные отступы. Отступы слева и справа от текста
    ```
    btn = Button(window, text="Кнопка", padx=20)  # ↔️ По 20px с каждой стороны
    ```
                  
- **pady**\
Вертикальные отступы. Отступы сверху и снизу от текста
    ```
    btn = Button(window, text="Кнопка", pady=10)  # ↕️ По 10px сверху и снизу
    ```
                  
- **cursor**\
Вид курсора. Какой курсор показывать при наведении на кнопку
    ```
    btn = Button(window, text="Кнопка", cursor="hand2")  # 👆 Курсор-рука
    btn2 = Button(window, text="Крестик", cursor="cross")  # ➕ Крестик
    ```
                  
- **activebackground**\
Фон при нажатии. Цвет фона, когда кнопка нажата или над ней курсор
    ```
    btn = Button(window, text="Кнопка", activebackground="red")  # 🔴 Красный при нажатии
    ```
                  
- **activeforeground**\
Текст при нажатии. Цвет текста, когда кнопка нажата или над ней курсор
    ```
    btn = Button(window, text="Кнопка", activeforeground="yellow")  # 💛 Жёлтый текст
    ```
                  
- **image**\
Изображение на кнопке. Показывает картинку вместо текста
    ```
    photo = PhotoImage(file="icon.png")  # 🖼️ Сначала загружаем картинку
    btn = Button(window, image=photo)    # 🖼️ Показываем картинку
    ```
                  
- **anchor**\
Выравнивание текста. Как выровнять текст внутри кнопки
    ```
    btn = Button(window, text="Кнопка", anchor="w")  # 📍 Выравнивание по левому краю
    # "n" (север/верх), "s" (юг/низ), "e" (восток/право), "w" (запад/лево)
    ```
                  
- **justify**\
Выравнивание многострочного текста. Выравнивание текста, если он занимает несколько строк
    ```
    btn = Button(window, text="Длинный\nтекст", justify="center")  # 📍 По центру
    # Варианты: "left", "center", "right"
    ```


## Entry
``` python
from tkinter import *

root = Tk()
root.geometry("300x150")

entry = Entry(
    root,
    width=30,            # ширина
    bg="lightyellow",    # цвет фона
    fg="darkblue",       # цвет текста
    font=("Arial", 12),  # шрифты
    justify=CENTER,      # центрируем
    bd=3,                # ширина границы
    relief="ridge"       # рельеф поля
)
entry.pack(pady=20)

root.mainloop()
```

#### Параметры Entry
|Парамметр      |Описание                                   |Код|
|---------------|-------------------------------------------|---|
|bd	            |Ширина границы в пикселях (по умолчанию 2) |```e = Entry(..., bd=4)```
|bg             |Цвет фона поля                             |```e = Entry(..., bg='blue')```
|command        |Функция или метод, вызываемый полем        |```e = Entry(..., command=click)```
|cursor         |Курсор при наведении мышки на поле; Все курсоры можно посмотреть по ссылке: https://metanit.com/python/tkinter/6.3.php |```e = Entry(..., cursor='hand2')```
|font           |Шрифт и размер текста на поле; также: bold - жирность, italic - курсив, underline - подчёркивание |```e = Entry(...,font=("Arial", 20, "italic"))```
|fg             |Цвет текста поля                           |```e = Entry(..., fg="red")```
|Exportselection|По умолчанию текст в виджете Entry автоматически экспортируется в буфер обмена. Чтобы избежать этого, используйте exportselection=0. |```e = Entry(..., exportselection=0)```
|Justify        |LEFT - выравнивание строк по левому краю; CENTER - выравнивание по центру; RIGHT - выравнивание по правому краю    |```e = Entry(..., justify=LEFT)```
|relief         |Граница (обводка) поля; GROOVE - тонкая граница; SUNKEN - впалая кнопка; RAISED - выпуклая кнопка; RIDGE - рельефная граница; FLAT - отсутствие границы    |```e = Entry(..., relief = RIDGE)```
|height         |Высота поля в текстовых строках (для текстовых кнопок); В пикселях (для изображений)   |```e = Entry(..., height=5)```
|state          |Активность поля; DISABLED - поле не активно (неотзывчиво); ACTIVE - поле активно (отзывчиво)   |```e = Entry(..., state="disabled")```

***Следующий код выводит список шрифтов, которые нам доступны:***
``` python
import tkinter
from tkinter import font

root = tkinter.Tk()
print(list(font.families()))
```

### Дополнительные окна
```python
# Кнопка для закрытия Всех окон
Button(root, text="Закрыть все", command=root.destroy).pack(pady=20)

# Автоматическое удаление. В данном случае через 5000 миллисекунд (5 секунд): 
extra_window = tk.Toplevel()
extra_window.after(5000, extra_window.destroy)  # Через 5000 миллисекунд

# модальное окно
Если нужно, чтобы второе окно блокировало ввод в главное (как диалог), используй grab_set().
win.grab_set()   # все события теперь только в это окно

# зависимость окна
Делает окно зависимым от главного: оно всегда поверх своего мастера и сворачивается/разворачивается вместе с ним.
win.transient(root)

# attributes() — специальные атрибуты
"-topmost" — поверх всех окон.
"-alpha" — прозрачность (от 0.0 до 1.0).
"-fullscreen" — полный экран.
"-toolwindow" — окно без иконки в панели задач (работает не везде).
win.attributes("-alpha", 0.8)        # полупрозрачное
win.attributes("-topmost", True)     # всегда сверху
win.attributes("-fullscreen", True)  # полноэкранный режим
```

### Диалоговые окна
Импорт модуля для работы с диалоговыми окнами
```
from tkinter import *
from tkinter import messagebox
```
 - 🔴 Окно ошибки\
Показывает красный значок с крестиком. Используется, когда что-то пошло не так.
    ```python
    messagebox.showerror(title='About notepad', message='Программа Notepad Version 0.0.1')
    ```
                  
 - ⚠️ Окно предупреждения\
Жёлтый треугольник с восклицательным знаком. Сообщает о важной, но не критичной ситуации.
    ```python
    messagebox.showwarning(title='About notepad', message='Программа Notepad Version 0.0.1')
    ```
                  
 - ℹ️ Информационное окно\
Синий значок «i» (информация). Используется для подсказок, результатов операций.
    ``` python
    messagebox.showinfo(title='About notepad', message='Программа Notepad Version 0.0.1')
    ```

#### Окна подтверждения операции
 - Да/Нет:
    ```python
    result = askyesno(title="Подтвержение операции", message="Подтвердить операцию?")
    ```
                  
 - ОК/Отмена:
    ```python
    result = askokcancel(title="Подтвержение операции", message="Подтвердить операцию?")
    ```

Реализуем подтверждение после нажатия на кнопку. Также используем условия и команду showinfo для подтверждения операции:
``` python
def cancel():
    result = messagebox.askyesno(title="Подтвержение операции", message="Подтвердить операцию?")
    if result:
        messagebox.showinfo("Результат", "Операция подтверждена")
    else:
        messagebox.showinfo("Результат", "Операция отменена")


button = Button(text="Кнопка", command=cancel)
button.place(x=40, y=50)
```

#### Закрытие окна
 - Ок/Отмена:
    ``` python
    answer = messagebox.askokcancel(title="Выход", message='Закрыть программу?')
    ```
 - Да/Нет:
    ``` python
    answer = messagebox.askquestion(title="Выход", message='Закрыть программу?')
    ```

#### Параметры Messagebox
|Название   |Описание                                                                                                                               |Пример
|-----------|---------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------|
|detail     |дополнительный текст, который отображается под основным сообщением                                                                     |```showinfo(..., detail="Ты - красавчик 😉")```
|icon       |иконка, которая отображается рядом с сообщением. Должна представлять одно из встроенных изображений: info, error, question или warning |```showinfo(..., icon="question")```
|default    |Кнопка по умолчанию. Должна представлять одно из встроенных значений: abort, retry, ignore, ok, cancel, no, yes                        |```showinfo(..., default="ok")```


## **filedialog** — выбор файлов и папок
- выбрать один файл для открытия (***askopenfilename***)
- выбрать несколько файлов сразу (***askopenfilenames***)
- выбрать папку (***askdirectory***)
- выбрать имя и место для сохранения файла (***asksaveasfilename***)

``` python
from tkinter import *
from tkinter import filedialog, ttk
```

### askopenfilename()
возвращает путь к выбранному файлу (строку). Если пользователь нажал «Отмена», возвращается пустая строка ("").
|Параметр       |Что делает                             |Пример|
|---------------|---------------------------------------|----------------------------------
|title	        |Заголовок окна	                        |```title="Выбери файл"```
|filetypes      |Фильтр типов файлов (список кортежей)  |```filetypes=(("Текстовые файлы", "*.txt"), ("Все файлы", "*.*"))```
|initialdir	    |Начальная папка	                    |```initialdir="C:/Users/Моё_имя/Desktop"```

*Полный пример с открытием файла и отображением его в Text:*
```python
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

root = Tk()
root.title("Текстовый редактор")
root.geometry("500x400")

# ---- Меню ----
main_menu = Menu(root)
file_menu = Menu(main_menu, tearoff=0)
file_menu.add_command(label="Открыть", command=open_file)
main_menu.add_cascade(label="Файл", menu=file_menu)
root.config(menu=main_menu)

# ---- Текстовое поле ----
text_area = Text(root, wrap=WORD, font=("Arial", 12))
text_area.pack(fill=BOTH, expand=True)

root.mainloop()
```
Пояснение:
- with open(...) as f — безопасное открытие файла (автоматически закрывает после чтения).
- text_area.delete(1.0, END) — удаляет весь текст из Text (первый символ строки 1, до конца).
- text_area.insert(1.0, content) — вставляет текст в начало.

### asksaveasfilename
возвращает путь, куда пользователь хочет сохранить файл. Если нажал «Отмена» — пустая строка.

Параметры такие же: title, filetypes, initialdir, можно задать defaultextension=".txt" (добавляет расширение, если пользователь его не написал).

```python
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
```

Добавь эту функцию в меню:
```python
file_menu.add_command(label="Сохранить", command=save_file)
```

### askopenfilenames Выбор нескольких файлов
Возвращает кортеж путей (можно перебрать в цикле)
```python
def open_multiple():
    files = filedialog.askopenfilenames(
        title="Выбери несколько файлов",
        filetypes=(("Текстовые", "*.txt"),)
    )
    for f in files:
        with open(f, 'r', encoding='utf-8') as file:
            content = file.read()
            text_area.insert(END, f"--- {f} ---\n{content}\n\n")
```

### askdirectory Выбор папки
возвращает путь к выбранной папке. Часто используется для выбора места сохранения.
```python
def select_folder():
    folder = filedialog.askdirectory(title="Выбери папку")
    if folder:
        label.config(text=f"Выбрана: {folder}")
```

## Метод pack()
способ расположить виджеты друг под другом или в ряд. Упаковывает виджеты последовательно
```python
widget.pack(параметры)
```
1. Размещаем виджет после его создания через переменную:
    ```python
    from tkinter import *

    root = Tk()
    root.geometry("300x200")

    l = Label(root, text="Я первая")
    l.pack()

    b = Button(root, text="Я кнопка")
    b.pack()

    e = Entry(root)
    e.pack()

    root.mainloop()
    ```

2. Размещаем виджет во время его создания:
    ```python
    from tkinter import *

    root = Tk()
    root.geometry("300x200")

    Label(root, text="Я первая").pack()
    Button(root, text="Я кнопка").pack()
    Entry(root).pack()

    root.mainloop()
    ```

***!!! В одном контейнере (окне или фрейме) нельзя смешивать pack() и grid()! Это вызовет ошибку.  !!!***

### Параметры pack()
|Название   |Описание                                                                                                                               |Пример
|-----------|---------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------|
|expand     |Если установлено значение true, виджет расширяется, чтобы заполнить все пространство, не используемое в родительском виджете   |```l.pack(expand=True)```
|fill       |Определяет, заполняет ли виджет дополнительное пространство, выделенное ему упаковщиком, или сохраняет свои собственные минимальные размеры: **NONE** - по умолчанию; **X** - заполнение только по горизонтали, **Y** - заполнение только по вертикали; **BOTH** - заполнение и по горизонтали, и по вертикали  |```l.pack(fill=X)```
|side       |Определяет, с какой стороны родительского виджета он будет упакован: **TOP** (по умолчанию), **BOTTOM**, **LEFT** или **RIGHT**.   |```l.pack(side=BOTTOM)```
|padx, pady	|Определяет, сколько пикселей нужно отступить от виджета по горизонтали и вертикали за пределами границ виджета |```l.pack(pady=10)```

```python
# side - сторона приклеивания
# разместим две кнопки – одну слева, другую справа.
Button(root, text="Левая", bg="lightblue").pack(side=LEFT)
Button(root, text="Правая", bg="lightgreen").pack(side=RIGHT)
# Если мы используем side=LEFT или RIGHT, виджеты встанут в ряд.

# fill - растягивание
# сделаем, чтобы кнопка занимала всю ширину окна.
Button(root, text="Широкая кнопка").pack(fill=X)

# expand – занимать ли свободное пространство
# Если expand=True, то при увеличении окна, виджет будет также будет расширяться. Часто используют вместе с fill.

# Кнопка будет растягиваться во все стороны при изменении окна
Button(root, text="Растяни меня").pack(expand=True, fill=BOTH)

# padx, pady – отступы
Label(root, text="С отступами").pack(padx=20, pady=10)
```

#### Пример
```python
# три кнопки – одна вверху (растянута по ширине), одна внизу (прижата к низу), одна по центру.

from tkinter import *

root = Tk()
root.geometry("300x200")

btn_top = Button(root, text="ВЕРХ", bg="orange")
btn_top.pack(side=TOP, fill=X)

btn_center = Button(root, text="ЦЕНТР", bg="lightgray")
btn_center.pack(expand=True)   # занимает всё свободное место по вертикали

btn_bottom = Button(root, text="НИЗ", bg="lightblue")
btn_bottom.pack(side=BOTTOM, fill=X)

root.mainloop()
```


## Метод grid()
менеджер геометрии, который размещает виджеты в таблице (сетке). Ты указываешь, в какой строке (row) и в каком столбце (column) должен находиться виджет, а grid() сам выравнивает их по сетке
```python
from tkinter import *

root = Tk()
root.geometry('300x200+400+300')

label1 = Label(root, text="1")
label1.grid(row=0, column=0)

label2 = Label(root, text="2")
label2.grid(row=0, column=1)

label3 = Label(root, text="3")
label3.grid(row=1, column=0)

label4 = Label(root, text="4")
label4.grid(row=1, column=1)

root.mainloop()
```
***!!! в одном окне или контейнере нельзя смешивать grid() и pack()​​​​​ !!!***

### Параметр **columnspan**
указывает, сколько столбцов должен занимать виджет (по умолчанию 1)
```python
widget.grid(row=..., column=..., columnspan=N)

# N — это целое число, обозначающее, на сколько столбцов (колонок) в сетке растянется виджет (например, columnspan=2 объединит две колонки)
```

### Параметр **rowspan**
казывает, сколько строк должен занимать виджет (по умолчанию 1)
```python
widget.grid(row=..., column=..., rowspan=N)

# N — это целое число, обозначающее, на сколько столбцов (колонок) в сетке растянется виджет (например, columnspan=2 объединит две колонки)
```

### Параметр **sticky** (привязка)
это параметр, который говорит виджету, к каким сторонам своей ячейки он должен «приклеиться». Если указать одну сторону — виджет прижмётся к ней. Если указать две противоположные стороны (например, "we"), виджет растянется между ними.

***!!! sticky работает только внутри ячейки, которую занимает виджет !!!***
#### Значения sticky
|Значение       |Что делает                                             |
|---------------|-------------------------------------------------------|
|"n" (north)    |Прижимает виджет к верхней границе ячейки
|"s" (south)	|Прижимает к нижней границе
|"e" (east)	    |Прижимает к правой границе
|"w" (west)	    |Прижимает к левой границе
|"nw"	        |Прижимает к верхнему левому углу
|"ne"	        |Прижимает к верхнему правому углу
|"sw"	        |Прижимает к нижнему левому углу
|"se"	        |Прижимает к нижнему правому углу
|"ns"	        |Растягивает виджет по вертикали (между верхом и низом)
|"ew"	        |Растягивает виджет по горизонтали (между левым и правым краем)
|"nsew"	        |Растягивает виджет по всем сторонам, заполняя всю ячейку

### **grid_columnconfigure()** и **grid_rowconfigure()** Управление растяжением сетки
позволяют настроить поведение строк и столбцов при изменении размера окна

Вохможновти:
- Указать, какие столбцы/строки должны растягиваться.
- Задать, в какой пропорции распределять свободное пространство.
- Зафиксировать минимальный или максимальный размер.

***!!! без grid_columnconfigure() и grid_rowconfigure() твоя сетка останется жёсткой и не будет адаптироваться под размер окна !!!***
```python
parent.grid_columnconfigure(номер_столбца, параметр=значение)
parent.grid_rowconfigure(номер_строки, параметр=значение)
```

#### **weight**
число, которое определяет, сколько «веса» получает столбец или строка при распределении свободного места. Чем больше weight, тем больше места достанется этому столбцу или строке

- Если weight=0 (по умолчанию), столбец/строка не растягивается.
- Если weight>0, столбец/строка растягивается пропорционально своему весу.
- Если у всех столбцов weight=0, они не растягиваются — виджеты остаются в центре.

```python
from tkinter import *

root = Tk()
root.title("weight пример")
root.geometry("400x200")

# Настраиваем вес для столбцов
root.grid_columnconfigure(0, weight=1)  # 1-й столбец получит 1/3 места
root.grid_columnconfigure(1, weight=2)  # 2-й столбец получит 2/3 места

Label(root, text="1/3", bg="lightblue").grid(row=0, column=0, sticky="nsew")
Label(root, text="2/3", bg="lightgreen").grid(row=0, column=1, sticky="nsew")

root.mainloop()
```

#### Другие параметры
|Параетр    |Что делает                                     |Пример          |
|-----------|-----------------------------------------------|----------------|
|minsize    |Минимальный размер столбца/строки (в пикселях) |```minsize=50```
|pad	    |Внешние отступы вокруг столбца/строки	        |```pad=5```    
```python
root.grid_columnconfigure(0, minsize=100)  # первый столбец не будет уже 100px
```

### Практический пример: Форма с растяжением
```python
# Сделаем форму, которая красиво растягивается при изменении размера окна.

from tkinter import *

root = Tk()
root.title("Форма с растяжением")
root.geometry("400x250")

# Настраиваем веса
root.grid_columnconfigure(0, weight=1)  # метки (1 часть)
root.grid_columnconfigure(1, weight=3)  # поля ввода (3 части)
root.grid_rowconfigure(0, weight=1)
root.grid_rowconfigure(1, weight=1)
root.grid_rowconfigure(2, weight=1)

# Заголовок (на всю ширину)
Label(root, text="Регистрация", font=("Arial", 14, "bold")).grid(row=0, column=0, columnspan=2, sticky="ew", pady=5)

# Поля
Label(root, text="Имя:").grid(row=1, column=0, sticky="e")
Entry(root).grid(row=1, column=1, sticky="ew", padx=5)

Label(root, text="Email:").grid(row=2, column=0, sticky="e")
Entry(root).grid(row=2, column=1, sticky="ew", padx=5)

# Кнопка
Button(root, text="Отправить").grid(row=3, column=0, columnspan=2, sticky="ew", pady=10)

root.mainloop()
```

### Сравнение weight VS sticky
|Параетр    |Что делает                                     |Где применяется         |
|-----------|-----------------------------------------------|------------------------|
|sticky	    |Растягивает виджет внутри его ячейки	        |У виджета (например, ```widget.grid(sticky="nsew"))```
|weight	    |Растягивает саму ячейку (столбец или строку)	|У родительского контейнера ```(parent.grid_columnconfigure(...))```

### Параметры grid
|Название       |Описание                                           |Пример                  |
|---------------|---------------------------------------------------|------------------------|
|column         |Столбец, в который нужно поместить виджет; По умолчанию 0 (крайний левый столбец)  |```btn.grid(row=1)```
|columnspan     |Сколько столбцов занимает виджет; По умолчанию 1   |```btn.grid(columnspan=3)```
|ipadx, ipady   |Сколько пикселей нужно добавить к границам виджета по горизонтали и вертикали  |```btn.grid(ipadx=5)```
|padx, pady     |Сколько пикселей нужно отступить от виджета по горизонтали и вертикали за пределами границ виджета |```btn.grid(padx=10)```
|row            |Строка, в которую нужно поместить виджет; по умолчанию это первая строка, которая еще пуста          |```btn.grid(row=4)```
|rowspan        |Сколько строк занимает виджет; По умолчанию 1      |```btn.grid(rowspan=2)```
|sticky         |По умолчанию виджет центрируется в своей ячейке    |```btn.grid(sticky=W+E)```

                  
### Дополнительные методы управления сеткой
Эти методы применяются к окну или Frame, а не к виджету.

|Метод	                |Параметр	    |Что делает	                                        |Пример                                         |
|-----------------------|---------------|---------------------------------------------------|-----------------------------------------------|
|grid_columnconfigure()	|index, weight	|Настройка поведения столбца (вес для растяжения)	|```parent.grid_columnconfigure(0, weight=1)```
|grid_rowconfigure()	|index, weight	|Настройка поведения строки (вес для растяжения)	|```parent.grid_rowconfigure(1, weight=2)```
|grid_columnconfigure()	|index, minsize	|Минимальная ширина столбца (в пикселях)	        |```parent.grid_columnconfigure(0, minsize=100)```
|grid_rowconfigure()	|index, minsize	|Минимальная высота строки (в пикселях)	            |```parent.grid_rowconfigure(0, minsize=50)```
|grid_columnconfigure()	|index, pad	    |Отступы вокруг столбца	                            |```parent.grid_columnconfigure(0, pad=5)```
|grid_rowconfigure()	|index, pad	    |Отступы вокруг строки	                            |```parent.grid_rowconfigure(0, pad=5)```
