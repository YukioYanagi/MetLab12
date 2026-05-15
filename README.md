Долгополов Андрей Дмитриевич, группа 221331, Лабораторная работа 12. Вариант 6

# Sales CRM API

REST API на FastAPI для CRM отдела продаж. Проект моделирует работу с клиентами, а также учитывает связанные сущности: контакты, сделки, задачи и этапы воронки продаж.

## Возможности

- CRUD для сущности `Client`
- валидация входных данных через Pydantic
- обработка ошибок `404`, `409`, `422`, `500`
- расчёт `health_score` клиента по бизнес-правилам CRM
- pytest-тесты для ключевых маршрутов
- Alembic-миграции для схемы БД
- Docker и `docker-compose` для запуска с PostgreSQL
- отчётные материалы по всем 10 заданиям лабораторной работы

## Стек

- Python 3.13
- FastAPI
- SQLAlchemy 2.0
- Alembic
- PostgreSQL / SQLite
- pytest

## Структура предметной области

- `clients` — компании и лиды, с которыми работает отдел продаж
- `contacts` — контакты внутри компании клиента
- `deals` — сделки по клиентам
- `tasks` — задачи менеджеров
- `pipeline_stages` — этапы воронки продаж

Основная REST-сущность в этой лабораторной работе: `Client`.

## Быстрый старт локально

1. Установите зависимости:

   ```bash
   pip install -r requirements.txt
   ```

2. Создайте `.env` на основе примера:

   ```bash
   copy .env.example .env
   ```

3. Примените миграции:

   ```bash
   alembic upgrade head
   ```

4. Запустите API:

   ```bash
   uvicorn app.main:app --reload
   ```

5. Откройте документацию:

   - Swagger UI: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
   - ReDoc: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

## Запуск через Docker

```bash
docker compose up --build
```

При старте контейнер API автоматически применяет `alembic upgrade head`, затем поднимает FastAPI на `http://localhost:8000`.

## Переменные окружения

| Переменная | По умолчанию | Назначение |
| --- | --- | --- |
| `DATABASE_URL` | `sqlite:///./crm.db` | URL базы данных для приложения |
| `API_KEY` | `change-me-for-local-dev` | API-ключ для `POST`, `PUT`, `DELETE` |
| `CORS_ORIGINS` | `http://localhost:3000,http://127.0.0.1:3000` | Разрешённые источники CORS |
| `POSTGRES_DB` | `crm_db` | Имя БД в Docker-среде |
| `POSTGRES_USER` | `crm_user` | Пользователь PostgreSQL |
| `POSTGRES_PASSWORD` | `crm_pass` | Пароль PostgreSQL |
| `POSTGRES_PORT` | `5432` | Порт PostgreSQL |

## API-эндпоинты

| Метод | URL | Назначение | Нужен API-ключ |
| --- | --- | --- | --- |
| `GET` | `/clients` | Список клиентов | нет |
| `POST` | `/clients` | Создать клиента | да |
| `GET` | `/clients/{id}` | Получить клиента по id | нет |
| `PUT` | `/clients/{id}` | Обновить клиента | да |
| `DELETE` | `/clients/{id}` | Удалить клиента | да |
| `GET` | `/health` | Проверка доступности сервиса | нет |

## Пример создания клиента

Запрос:

```bash
curl -X POST http://127.0.0.1:8000/clients ^
  -H "Content-Type: application/json" ^
  -H "X-API-Key: change-me-for-local-dev" ^
  -d "{\"code\":\"CLT-2026-00001\",\"company_name\":\"Northwind Sales\",\"contact_email\":\"ops@northwind.example\",\"phone\":\"+7 999 111 22 33\",\"industry\":\"Retail\",\"status\":\"qualified\",\"annual_revenue\":\"650000.00\",\"lead_source\":\"referral\",\"account_manager\":\"Elena Petrova\",\"notes\":\"Key B2B account.\"}"
```

Ответ:

```json
{
  "code": "CLT-2026-00001",
  "company_name": "Northwind Sales",
  "contact_email": "ops@northwind.example",
  "phone": "+7 999 111 22 33",
  "industry": "Retail",
  "status": "qualified",
  "annual_revenue": "650000.00",
  "lead_source": "referral",
  "account_manager": "Elena Petrova",
  "notes": "Key B2B account.",
  "id": 1,
  "health_score": 66,
  "created_at": "2026-05-15T09:00:00Z",
  "updated_at": "2026-05-15T09:00:00Z"
}
```

## Пример ошибки валидации

```json
{
  "detail": [
    {
      "type": "string_pattern_mismatch",
      "loc": ["body", "code"],
      "msg": "String should match pattern '^CLT-\\d{4}-\\d{5}$'",
      "input": "BAD"
    }
  ]
}
```

## Тесты

```bash
pytest
```

Тесты покрывают:

- создание клиента;
- получение списка и объекта по id;
- обновление;
- удаление;
- несуществующий id;
- невалидные данные;
- защиту write-эндпоинтов API-ключом;
- конфликт уникальных полей.

## Миграции

Примеры команд:

```bash
alembic upgrade head
alembic downgrade -1
```

## Отчёт по лабораторной

- Общий отчёт: [docs/lab_report.md](/C:/Users/user/Documents/GitHub/MetLab12/docs/lab_report.md)
- Рефакторинг: [docs/task_03_refactoring.md](/C:/Users/user/Documents/GitHub/MetLab12/docs/task_03_refactoring.md)
- Объяснение логики: [docs/task_05_explanation.md](/C:/Users/user/Documents/GitHub/MetLab12/docs/task_05_explanation.md)
- Security review: [docs/task_08_security_review.md](/C:/Users/user/Documents/GitHub/MetLab12/docs/task_08_security_review.md)
- SQL-отчёт: [docs/task_09_sql_report.md](/C:/Users/user/Documents/GitHub/MetLab12/docs/task_09_sql_report.md)
- Регулярное выражение: [docs/task_10_regex.md](/C:/Users/user/Documents/GitHub/MetLab12/docs/task_10_regex.md)
