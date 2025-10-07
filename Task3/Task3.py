import tkinter as tk
from tkinter import messagebox
import logging
from datetime import datetime
import io
import sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

logging.basicConfig(
    filename="session_log.txt",
    level=logging.INFO,
    format="[{asctime}] {message}",
    style="{",
    encoding="utf-8"
)


logging.info("Програма запущена")

root = tk.Tk()
root.title("Арифметичний калькулятор")
root.geometry("400x350")

num1 = tk.StringVar()
num2 = tk.StringVar()
operation = tk.StringVar(value="+")

def import_data():
    try:
        with open("input_data.txt", "r", encoding="utf-8") as f:
            data = f.read().split()
            num1.set(data[0])
            num2.set(data[1])
        logging.info(f"Імпортовано дані: {data[0]}, {data[1]}")
        messagebox.showinfo("Імпорт", "Дані успішно імпортовано!")
    except Exception as e:
        messagebox.showerror("Помилка", f"Не вдалося імпортувати дані: {e}")

def calculate():
    try:
        a = float(num1.get())
        b = float(num2.get())
        op = operation.get()

        if op == "+":
            result = a + b
        elif op == "-":
            result = a - b
        elif op == "*":
            result = a * b
        elif op == "/":
            if b == 0:
                raise ZeroDivisionError
            result = a / b
        elif op == "^":
            result = a ** b
        else:
            raise ValueError("Невідома операція")

        output = f"{a} {op} {b}, Результат: {result}"
        result_label.config(text=f"Результат: {result}")
        logging.info(f"Обрана операція: {op}")
        logging.info(f"Результат: {result}")
        return output
    except ZeroDivisionError:
        messagebox.showerror("Помилка", "Ділення на нуль!")
    except Exception as e:
        messagebox.showerror("Помилка", str(e))

def export_result():
    output = calculate()
    if output:
        with open("output_data.txt", "w", encoding="utf-8") as f:
            f.write(output)
        logging.info("Результат експортовано у файл output_data.txt")
        messagebox.showinfo("Експорт", "Результат збережено у файл!")

def on_exit():
    logging.info("Програму завершено")
    root.destroy()

tk.Label(root, text="Число 1:").pack(pady=5)
tk.Entry(root, textvariable=num1).pack()

tk.Label(root, text="Число 2:").pack(pady=5)
tk.Entry(root, textvariable=num2).pack()

tk.Label(root, text="Оберіть операцію:").pack(pady=5)

for text, val in [("Додавання (+)", "+"),
                  ("Віднімання (-)", "-"),
                  ("Множення (*)", "*"),
                  ("Ділення (/)", "/"),
                  ("Піднесення в степінь (^)", "^")]:
    tk.Radiobutton(root, text=text, variable=operation, value=val).pack(anchor="w")

tk.Button(root, text="Імпортувати вхідні дані", command=import_data).pack(pady=5)
tk.Button(root, text="Обчислити", command=calculate).pack(pady=5)
tk.Button(root, text="Експортувати результат", command=export_result).pack(pady=5)

result_label = tk.Label(root, text="Результат: —", font=("Arial", 12, "bold"))
result_label.pack(pady=10)

root.protocol("WM_DELETE_WINDOW", on_exit)
root.mainloop()

