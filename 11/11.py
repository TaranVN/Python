import tkinter as tk
from tkinter import ttk, messagebox, filedialog

class MyApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Таран Виталий Николаевич")
        self.geometry("700x500")
        self.resizable(False, False)
        self.create_tabs()

    def create_tabs(self):
        notebook = ttk.Notebook(self)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)

        calc_tab = ttk.Frame(notebook)
        notebook.add(calc_tab, text="Калькулятор")
        self.create_calculator(calc_tab)

        checkbox_tab = ttk.Frame(notebook)
        notebook.add(checkbox_tab, text="Чекбоксы")
        self.create_checkboxes(checkbox_tab)

        text_tab = ttk.Frame(notebook)
        notebook.add(text_tab, text="Текст")
        self.create_text_widget(text_tab)

    def create_calculator(self, parent):
        frame = ttk.LabelFrame(parent, text="Калькулятор двух чисел", padding=10)
        frame.pack(padx=10, pady=10)

        ttk.Label(frame, text="Первое число:").grid(row=0, column=0, padx=5, pady=5)
        self.num1_entry = ttk.Entry(frame)
        self.num1_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(frame, text="Второе число:").grid(row=1, column=0, padx=5, pady=5)
        self.num2_entry = ttk.Entry(frame)
        self.num2_entry.grid(row=1, column=1, padx=5, pady=5)

        self.op_var = tk.StringVar(value="+")
        op_combo = ttk.Combobox(frame, values=["+", "-", "*", "/"], state="readonly", textvariable=self.op_var)
        op_combo.grid(row=2, column=0, columnspan=2, pady=5)

        ttk.Button(frame, text="Вычислить", command=self.calculate).grid(row=3, column=0, columnspan=2, pady=5)
        self.calc_result = ttk.Label(frame, text="", font=("Arial", 14))
        self.calc_result.grid(row=4, column=0, columnspan=2, pady=5)

    def calculate(self):
        try:
            a = float(self.num1_entry.get())
            b = float(self.num2_entry.get())
            op = self.op_var.get()
            if op == "+":
                res = a + b
            elif op == "-":
                res = a - b
            elif op == "*":
                res = a * b
            elif op == "/" and b != 0:
                res = a / b
            else:
                res = "Деление на ноль невозможно!"
            self.calc_result.config(text=f"Результат: {res}")
        except:
            messagebox.showerror("Ошибка", "Введите корректные числа")

    def create_checkboxes(self, parent):
        frame = ttk.LabelFrame(parent, text="Выбор вариантов", padding=10)
        frame.pack(padx=10, pady=10)

        self.var1 = tk.IntVar()
        self.var2 = tk.IntVar()
        self.var3 = tk.IntVar()

        ttk.Checkbutton(frame, text="Первый", variable=self.var1).pack(anchor="w")
        ttk.Checkbutton(frame, text="Второй", variable=self.var2).pack(anchor="w")
        ttk.Checkbutton(frame, text="Третий", variable=self.var3).pack(anchor="w")

        ttk.Button(frame, text="Подтвердить выбор", command=self.show_selection).pack(pady=10)

    def show_selection(self):
        selected = []
        if self.var1.get(): selected.append("Первый")
        if self.var2.get(): selected.append("Второй")
        if self.var3.get(): selected.append("Третий")
        if selected:
            messagebox.showinfo("Выбор", "Вы выбрали: " + ", ".join(selected))
        else:
            messagebox.showwarning("Предупреждение", "Ничего не выбрано")

    def create_text_widget(self, parent):
        frame = ttk.LabelFrame(parent, text="Работа с текстом", padding=10)
        frame.pack(fill="both", expand=True, padx=10, pady=10)

        self.text_area = tk.Text(frame, wrap="word")
        self.text_area.pack(fill="both", expand=True, padx=5, pady=5)

        menubar = tk.Menu(self)
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Загрузить файл", command=self.load_text_file)
        menubar.add_cascade(label="Файл", menu=file_menu)
        self.config(menu=menubar)

    def load_text_file(self):
        filename = filedialog.askopenfilename(title="Выберите текстовый файл",
                                              filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
        if filename:
            with open(filename, "r", encoding="utf-8") as f:
                content = f.read()
            self.text_area.delete(1.0, tk.END)
            self.text_area.insert(tk.END, content)


if __name__ == "__main__":
    app = MyApp()
    app.mainloop()
