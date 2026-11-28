# Лабораторная работа 6: Введение в FastAPI

**Выполнила:** Титова Е.В., группа МОА-241

## Задание 1: Подготовительный этап

### Что сделано:
- Создан проект с помощью `uv init`.
- Установлены зависимости `fastapi`, `uvicorn`.
- Создано минимальное приложение FastAPI с корневым маршрутом `GET /`.
- Приложение запущено и проверено.

### Скриншоты:

**1. Корневой маршрут (`http://127.0.0.1:8000`):**
![JSON-ответ](images/01_root.png)

**2. Документация Swagger UI (`http://127.0.0.1:8000/docs`):**
![Swagger UI](images/02_docs.png)

**3. Документация ReDoc (`http://127.0.0.1:8000/redoc`):**
![ReDoc](images/03_redoc.png)

### Коммит:
```bash
git commit -m "init: a basic FastAPI application with a root route"

## Задание 2: Эндпоинт с path и query параметрами

**Что сделано:**
- Добавлен эндпоинт `GET /items/{item_id}` с обязательным path-параметром `item_id` (int) и необязательным query-параметром `q` (str).

**Скриншот:**

**Проверка в браузере (`/items/42?q=test`):**
![JSON-ответ](images/04_item.png)

**Коммит:**
```bash
git commit -m "feat: add /items/{item_id} endpoint with query parameter"

## Задание 3: Модель Pydantic и POST-запрос

**Скриншот:**
![Swagger POST](images/05_post.png)

## Задание 4: Вынос маршрутов в APIRouter

**Что сделано:**
- Создана директория `app/routers/`.
- Все эндпоинты для товаров (`GET /items/{item_id}`, `POST /items/`) перенесены в `app/routers/items.py` с использованием `APIRouter`.
- Роутер подключен в главном файле приложения через `app.include_router()`.

**Скриншот:**

**Swagger UI с группой "items":**
![Swagger Items](images/06_router.png)

**Коммит:**
```bash
git commit -m "refactor: move items routes to separate APIRouter"

## Задание 5: Конфигурация через Pydantic Settings

**Что сделано:**
- Установлен `pydantic-settings`.
- Создан `app/config.py` с классом `Settings`.
- Создан файл `.env` (добавлен в `.gitignore`).
- В `main.py` заголовок приложения берётся из настроек.
- Добавлен эндпоинт `GET /info`, возвращающий настройки.

**Скриншот:**

**Результат запроса `/info` (items_per_page = 20 из .env):**
![Info endpoint](images/07_info.png)

**Коммит:**
```bash
git commit -m "feat: add configuration via Pydantic Settings"

## Задание 6: Обработка ошибок и улучшение документации

**Что сделано:**
- Добавлена имитация БД (`fake_db`) и обработка 404 через `HTTPException`.
- Параметры `item_id` и `q` описаны через `Path` и `Query`.
- В модели `Item` поля описаны через `Field` (с примерами).
- В `main.py` добавлены метаданные (title, description, version, contact).

**Скриншоты:**

**1. Ошибка 404 при запросе несуществующего товара:**
![404 Error](images/08_404.png)

**2. Swagger UI с описаниями полей:**
![Swagger Docs](images/09_docs_info.png)

**Коммит:**
```bash
git commit -m "feat: error handling and improved documentation"

## Задание 7: Самостоятельная работа

**Что сделано:**
- Добавлен эндпоинт `PUT /items/{item_id}` для обновления товара.
- Реализована проверка существования товара (404).
- Реализована валидация уникальности имени товара (400, если имя уже занято другим товаром).

**Скриншоты:**

**1. Swagger UI с PUT-запросом:**
![PUT Endpoint](images/10_put.png)

**2. Ошибка 404 при обновлении несуществующего товара:**
![PUT 404](images/11_put_404.png)

**Коммит:**
```bash
git commit -m "feat: add PUT endpoint for updating items with uniqueness validation"

## Задание 8: Логирование

**Что сделано:**
- Создан модуль `app/logger.py` с настройкой логирования (консоль + файл `logs/app.log`).
- В эндпоинты `GET /items/{item_id}`, `POST /items/`, `PUT /items/{item_id}` добавлены записи `INFO` и `WARNING`.

**Скриншоты:**

**1. Логи в консоли при запросе товара:**
![Console Logs](images/12_console_logs.png)

**2. Файл `logs/app.log`:**
![Log File](images/13_log_file.png)

**Коммит:**
```bash
git commit -m "feat: add logging for item endpoints"