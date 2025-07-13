import json
import argparse
from typing import Optional

import requests
import tkinter as tk
from tkinter import ttk


class BabitWidget(tk.Tk):
    def __init__(self, data_file: str = "sample_data.json", api_url: Optional[str] = None, api_key: Optional[str] = None):
        super().__init__()
        self.title("Виджет Babit")
        self.geometry("600x400")
        self.resizable(True, True)
        self.api_key = api_key
        if api_url:
            self.data = self.load_data_from_api(api_url)
        else:
            self.data = self.load_data_from_file(data_file)
        self.create_widgets()

    def load_data_from_file(self, path: str):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)

    def load_data_from_api(self, url: str):
        headers = {}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        return response.json()

    def create_widgets(self):
        notebook = ttk.Notebook(self)
        notebook.pack(fill=tk.BOTH, expand=True)

        self.add_table_tab(notebook, "Ордеры", self.data.get("orders", []))
        self.add_table_tab(notebook, "Контракты", self.data.get("contracts", []))
        self.add_table_tab(notebook, "Сделки", self.data.get("trades", []))
        self.add_balance_tab(notebook, self.data.get("balance", {}))

    def add_table_tab(self, notebook: ttk.Notebook, title: str, rows: list):
        frame = ttk.Frame(notebook)
        notebook.add(frame, text=title)
        if not rows:
            ttk.Label(frame, text="Нет данных").pack(padx=10, pady=10)
            return

        columns = list(rows[0].keys())
        tree = ttk.Treeview(frame, columns=columns, show="headings")
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, anchor=tk.CENTER)
        for row in rows:
            tree.insert("", tk.END, values=[row[col] for col in columns])
        tree.pack(fill=tk.BOTH, expand=True)

    def add_balance_tab(self, notebook: ttk.Notebook, balance: dict):
        frame = ttk.Frame(notebook)
        notebook.add(frame, text="Баланс")
        if not balance:
            ttk.Label(frame, text="Нет данных о балансе").pack(padx=10, pady=10)
            return

        available = balance.get("available", 0)
        change_percent = balance.get("change_percent", 0)

        ttk.Label(frame, text=f"Доступный баланс: {available}").pack(padx=10, pady=10)
        ttk.Label(frame, text=f"Изменение %: {change_percent}").pack(padx=10, pady=10)


def main() -> None:
    parser = argparse.ArgumentParser(description="Виджет Babit")
    parser.add_argument("--data-file", default="sample_data.json", help="Путь к JSON файлу с данными")
    parser.add_argument("--api-url", help="URL API, возвращающего данные в формате JSON")
    parser.add_argument("--api-key", help="API ключ для авторизации в сервисе")
    args = parser.parse_args()

    widget = BabitWidget(data_file=args.data_file, api_url=args.api_url, api_key=args.api_key)
    widget.mainloop()


if __name__ == "__main__":
    main()
