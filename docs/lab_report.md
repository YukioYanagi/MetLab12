# Лабораторная работа: CRM для отдела продаж

## Тема

Предметная область: `Клиенты, сделки, контакты, задачи, воронка продаж`.

Основная CRUD-сущность проекта: `Client`.

## Карта выполненных заданий

| Задание | Что сделано | Основные файлы |
| --- | --- | --- |
| 1 | Сгенерировано FastAPI CRUD-приложение для клиентов CRM | `app/main.py`, `app/models.py`, `app/schemas.py`, `app/crud.py` |
| 2 | Сгенерированы pytest-тесты на CRUD и граничные случаи | `tests/test_clients_api.py`, `tests/test_client_health.py` |
| 3 | Выполнен рефакторинг плохой функции из CRM-тематики | `docs/task_03_refactoring.md`, `app/services/bonus.py` |
| 4 | Добавлены `Dockerfile` и `docker-compose.yml` с PostgreSQL и миграциями | `Dockerfile`, `docker-compose.yml`, `alembic/` |
| 5 | Объяснён фрагмент бизнес-логики расчёта health score | `docs/task_05_explanation.md`, `app/services/client_health.py` |
| 6 | Подготовлена полная проектная документация | `README.md` |
| 7 | Сгенерированы миграции БД с таблицами, связями и индексами | `alembic/versions/` |
| 8 | Проведён security review и внесены исправления | `docs/task_08_security_review.md`, `app/security.py` |
| 9 | Сгенерирован аналитический SQL-запрос и его объяснение | `sql/top_clients_by_closed_revenue_last_quarter.sql`, `docs/task_09_sql_report.md` |
| 10 | Создано регулярное выражение и тестовый скрипт | `docs/task_10_regex.md`, `scripts/test_client_code_regex.py` |
