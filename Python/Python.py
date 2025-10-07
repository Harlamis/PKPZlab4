import re
import tkinter as tk
from tkinter import messagebox

def process_text():
    text = text_input.get("1.0", tk.END).strip()
    
    if not text:
        messagebox.showwarning("Error", "Please enter text!")
        return

    # Записуємо текст у файл TF_1.txt
    with open("TF_1.txt", "w", encoding="utf-8") as f:
        f.write(text)
    
    # Знаходимо всі послідовності цифр
    numbers = re.findall(r'\d+', text)

    # Записуємо кожне число в окремий рядок TF_2.txt
    with open("TF_2.txt", "w", encoding="utf-8") as f:
        for num in numbers:
            f.write(num + "\n")

    # Виводимо знайдені цифри у текстовому полі
    output_box.config(state="normal")
    output_box.delete("1.0", tk.END)
    if numbers:
        for num in numbers:
            output_box.insert(tk.END, num + "\n")
    else:
        output_box.insert(tk.END, "No digits")
    output_box.config(state="disabled")

    messagebox.showinfo("Done", "Processing finished\nFiles TF_1.txt and TF_2.txt created.")

# Створюємо GUI
root = tk.Tk()
root.title("Digits Processor")
root.geometry("500x450")
root.config(bg="#f0f0f0")

tk.Label(root, text="Enter text:", bg="#f0f0f0", font=("Arial", 12)).pack(pady=5)
text_input = tk.Text(root, height=8, width=55, wrap="word", font=("Arial", 10))
text_input.pack(pady=5)

tk.Button(root, text="Process text", font=("Arial", 11, "bold"), bg="#0078D7", fg="white",
          command=process_text).pack(pady=10)

tk.Label(root, text="Found digits:", bg="#f0f0f0", font=("Arial", 12)).pack(pady=5)
output_box = tk.Text(root, height=10, width=55, state="disabled", font=("Consolas", 10))
output_box.pack(pady=5)

root.mainloop()
