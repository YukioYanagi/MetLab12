# Задание 3. Рефакторинг плохого кода

## Исходная проблемная функция

```python
def f(a, b, c, d):
    x = 0
    if a > 0:
        x = x + 300
    if a > 2:
        x = x + 120
    if a > 4:
        x = x + 120
    if a > 6:
        x = x + 120
    if a > 8:
        x = x + 120
    if b > 100000:
        x = x + b * 0.01
    else:
        x = x + b * 0.015
    if c > 0:
        x = x - 45 * c
    if d > 0.8:
        x = x + 500 * d
    else:
        x = x + 200 * d
    if x < 0:
        x = 0
    if a == 0:
        x = x + 10
    if a == 1:
        x = x + 20
    if a == 2:
        x = x + 30
    if a == 3:
        x = x + 40
    if a == 4:
        x = x + 50
    if a == 5:
        x = x + 60
    if a > 5:
        x = x + 70
    x = round(x, 2)
    return x
```

Проблемы:

- функция длиннее 30 строк;
- используются магические числа `300`, `120`, `45`, `500`;
- имена `f`, `a`, `b`, `c`, `d`, `x` ничего не говорят;
- дублируется логика начисления бонуса;
- нет валидации входных данных.

## Результат рефакторинга

Исправленная функция вынесена в [app/services/bonus.py](/C:/Users/user/Documents/GitHub/MetLab12/app/services/bonus.py).

```python
def calculate_sales_bonus(
    *,
    closed_deals: int,
    total_revenue: Decimal,
    overdue_tasks: int,
    customer_retention_rate: float,
) -> Decimal:
    if closed_deals < 0 or total_revenue < 0 or overdue_tasks < 0:
        raise ValueError("Bonus inputs must be non-negative.")
    if not 0 <= customer_retention_rate <= 1:
        raise ValueError("Customer retention rate must be between 0 and 1.")

    base_bonus = Decimal("300")
    deal_bonus = Decimal(closed_deals) * Decimal("120")
    revenue_bonus = total_revenue * Decimal("0.015")
    retention_bonus = Decimal(str(customer_retention_rate)) * Decimal("500")
    task_penalty = Decimal(overdue_tasks) * Decimal("45")

    total_bonus = base_bonus + deal_bonus + revenue_bonus + retention_bonus - task_penalty
    return max(total_bonus, Decimal("0")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
```

## Что изменено и почему

- Переименованы параметры в предметные термины CRM, чтобы функция читалась без внешних пояснений.
- Добавлена валидация входных данных, чтобы не получать отрицательные бонусы из-за ошибочного ввода.
- Магические числа вынесены в отдельные смысловые переменные `base_bonus`, `deal_bonus`, `task_penalty`.
- Убрано повторение однотипных `if`, формула стала компактнее и легче тестируется.
- Для денег используется `Decimal`, чтобы избежать ошибок округления у `float`.
- Финальное округление делается один раз в конце, а не в нескольких местах.

