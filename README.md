# Виджет Babit

Пример виджета на `Tkinter` для просмотра данных торговой платформы **Babit**. Виджет отображает ордера, контракты, историю сделок и баланс аккаунта.

## Требования
- Python 3.12+
- Tkinter (обычно уже установлен вместе с Python)
- requests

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

## Файлы
- `babit_widget.py` — код виджета
- `sample_data.json` — пример данных
- `requirements.txt` — зависимости
