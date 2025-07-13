import argparse
import json
import os
from typing import Optional, Dict, Any

import requests
import customtkinter as ctk
from tkinter import ttk
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

CONFIG_PATH = "config.json"


def load_config(path: str) -> Dict[str, Any]:
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_config(path: str, cfg: Dict[str, Any]) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(cfg, f, ensure_ascii=False, indent=2)


class BabitWidget(ctk.CTk):
    def __init__(self, data_file: str = "sample_data.json", api_url: Optional[str] = None,
                 api_key: Optional[str] = None, config_path: str = CONFIG_PATH) -> None:
        super().__init__()
        ctk.set_appearance_mode("system")
        ctk.set_default_color_theme("dark-blue")

        self.title("Виджет Babit")
        self.config_path = config_path
        self.api_url = api_url
        self.data_file = data_file

        width = 350
        height = 600
        self.geometry(f"{width}x{height}+{self.winfo_screenwidth() - width}+0")
        self.minsize(300, 400)
        self.resizable(True, True)
        self.attributes("-topmost", True)

        cfg = load_config(self.config_path)
        self.api_key = api_key or cfg.get("api_key")
        if self.api_url:
            self.data = self.load_data_from_api(self.api_url)
        else:
            self.data = self.load_data_from_file(self.data_file)

        self.create_widgets()

    def ask_api_key(self) -> Optional[str]:
        dialog = ctk.CTkInputDialog(text="Введите API ключ", title="API ключ")
        key = dialog.get_input()
        if key:
            self.api_key = key
            save_config(self.config_path, {"api_key": key})
        return key

    def load_data_from_file(self, path: str) -> Dict[str, Any]:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)

    def load_data_from_api(self, url: str) -> Dict[str, Any]:
        while True:
            headers = {}
            if self.api_key:
                headers["Authorization"] = f"Bearer {self.api_key}"
            response = requests.get(url, headers=headers, timeout=10)
            if response.status_code == 401:
                self.ask_api_key()
                continue
            response.raise_for_status()
            return response.json()

    def create_widgets(self) -> None:
        tabs = ctk.CTkTabview(self)
        tabs.pack(fill="both", expand=True, padx=5, pady=5)

        self.add_table_tab(tabs, "Ордеры", self.data.get("orders", []))
        self.add_table_tab(tabs, "Контракты", self.data.get("contracts", []))
        self.add_table_tab(tabs, "Сделки", self.data.get("trades", []))
        self.add_balance_tab(tabs, self.data.get("balance", {}))
        self.add_chart_tab(tabs, self.data.get("orders", []))

    def add_table_tab(self, tabs: ctk.CTkTabview, title: str, rows: list) -> None:
        frame = tabs.add(title)
        if not rows:
            ctk.CTkLabel(frame, text="Нет данных").pack(padx=10, pady=10)
            return

        columns = list(rows[0].keys())
        tree = ttk.Treeview(frame, columns=columns, show="headings", height=8)
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, anchor="center")
        for row in rows:
            tree.insert("", "end", values=[row[col] for col in columns])
        tree.pack(fill="both", expand=True)

    def add_balance_tab(self, tabs: ctk.CTkTabview, balance: Dict[str, Any]) -> None:
        frame = tabs.add("Баланс")
        if not balance:
            ctk.CTkLabel(frame, text="Нет данных о балансе").pack(padx=10, pady=10)
            return

        available = balance.get("available", 0)
        change_percent = balance.get("change_percent", 0)

        ctk.CTkLabel(frame, text=f"Доступный баланс: {available}").pack(padx=10, pady=10)
        ctk.CTkLabel(frame, text=f"Изменение %: {change_percent}").pack(padx=10, pady=10)

    def add_chart_tab(self, tabs: ctk.CTkTabview, orders: list) -> None:
        frame = tabs.add("График")
        if not orders:
            ctk.CTkLabel(frame, text="Нет данных").pack(padx=10, pady=10)
            return

        prices = [o.get("price", 0) for o in orders]
        quantities = [o.get("quantity", 0) for o in orders]

        fig = Figure(figsize=(3, 2), dpi=100)
        ax = fig.add_subplot(111)
        ax.bar(range(len(prices)), prices, label="Цена")
        ax.plot(range(len(quantities)), quantities, color="orange", marker="o", label="Количество")
        ax.legend()
        ax.set_xlabel("Ордер")
        canvas = FigureCanvasTkAgg(fig, master=frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Виджет Babit")
    parser.add_argument("--data-file", default="sample_data.json", help="Путь к JSON файлу с данными")
    parser.add_argument("--api-url", help="URL API, возвращающего данные в формате JSON")
    parser.add_argument("--api-key", help="API ключ для авторизации")
    parser.add_argument("--config", default=CONFIG_PATH, help="Путь к config.json")
    args = parser.parse_args()

    app = BabitWidget(data_file=args.data_file, api_url=args.api_url, api_key=args.api_key, config_path=args.config)
    app.mainloop()


if __name__ == "__main__":
    main()
