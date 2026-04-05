# README.md

## Установка

1. Клонировать репозиторий:

```bash id="9n2z3k"
git clone <repo_url>
cd avito
```

2. Создать виртуальное окружение:

```bash id="x4l8dm"
python3 -m venv .venv
source .venv/bin/activate
```

3. Установить зависимости:

```bash id="5p1cqw"
pip install -r requirements.txt
```

---

## Запуск тестов

Запуск всех тестов:

```bash id="q1m7yt"
pytest
```

Запуск с генерацией отчёта:

```bash id="r8v3ka"
pytest --alluredir=allure-results
```

---

## Структура проекта

* `tests/` — тесты
* `api_client.py` — работа с API
* `conftest.py` — фикстуры
* `data_generator.py` — генерация тестовых данных


---

## Allure отчёт
![Allure Report](images/allure.png)