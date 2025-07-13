# Виджет Babit

Современный виджет на `customtkinter` для просмотра данных торговой платформы **Babit**. Виджет отображает ордера, контракты, историю сделок, баланс аккаунта и график по ордерам.

## Требования
- Python 3.12+
- Tkinter (обычно уже установлен вместе с Python)
- requests
- customtkinter
- matplotlib

## Установка
```bash
pip install -r requirements.txt
```

## Запуск
Запустите виджет с данными из файла:
```bash
python babit_widget.py --data-file sample_data.json
```

Или укажите URL API, возвращающего JSON в формате, аналогичном `sample_data.json`:
```bash
python babit_widget.py --api-url https://example.com/api/widget
```

Если сервис требует авторизации, передайте API ключ:
```bash
python babit_widget.py --api-url https://example.com/api/widget --api-key ВАШ_КЛЮЧ
```

При первом запуске виджет запросит API-ключ и сохранит его в `config.json`, чтобы не вводить его снова. Если ключ окажется неверным, окно ввода появится повторно.

## Файлы
- `babit_widget.py` — код виджета
- `sample_data.json` — пример данных
- `requirements.txt` — зависимости
- `config.json` — сохранённый API‑ключ
