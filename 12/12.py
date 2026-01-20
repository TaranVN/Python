import tkinter as tk
from tkinter import messagebox, filedialog
import requests
import json

def fetch_github_data():
    repo = entry.get().strip()
    if "/" not in repo:
        messagebox.showwarning("Ошибка", "Введите в формате owner/repo")
        return

    url = f"https://api.github.com/repos/{repo}"
    try:
        response = requests.get(url)
        response.raise_for_status()
    except Exception as e:
        messagebox.showerror("Ошибка запроса", str(e))
        return

    data = response.json()

    result = {
        'company': data.get('owner', {}).get('company'),
        'created_at': data.get('created_at'),
        'email': data.get('owner', {}).get('email'),
        'id': data.get('id'),
        'name': data.get('name'),
        'url': data.get('html_url')
    }

    output_file = f"github_{repo.replace('/', '_')}.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(result, f, indent=4, ensure_ascii=False)

    result_text.delete(1.0, tk.END)
    result_text.insert(tk.END, json.dumps(result, indent=4, ensure_ascii=False))

    messagebox.showinfo("Успех", f"Данные сохранены в файл:\n{output_file}")


root = tk.Tk()
root.title("GitHub Repository Info")
root.geometry("700x500")

label = tk.Label(root, text="Введите репозиторий (owner/repo):")
label.pack(pady=10)

entry = tk.Entry(root, width=50)
entry.pack(pady=5)
entry.insert(0, "rust-lang/rust")

fetch_button = tk.Button(root, text="Получить данные", command=fetch_github_data)
fetch_button.pack(pady=10)

result_label = tk.Label(root, text="Результат:")
result_label.pack(pady=10)

result_text = tk.Text(root, height=15, width=80)
result_text.pack(pady=10)

root.mainloop()
