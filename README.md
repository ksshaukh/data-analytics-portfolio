# Ксения Шаухина · Аналитик данных

Python · SQL · SQLite · pandas · scikit-learn · Excel

| Проект | Задача | Результат на синтетических данных | Код |
|---|---|---|---|
| [Отток абонентов](telecom-churn/) | Выбрать 100 абонентов для звонка | 46 будущих отключений в списке при 15,1 ожидаемых в случайной сотне | [Python](telecom-churn/churn.py) · [SQL](telecom-churn/rates.sql) |
| [Интернет-магазин](ecommerce-analytics/) | Учесть частичные возвраты в выручке | Исправлен двойной учёт на 1 200 ₽. Итог — 3 900 ₽ | [SQL](ecommerce-analytics/revenue.sql) · [Сверка](ecommerce-analytics/control.sql) |
| [Реклама сайта услуг](lead-reporting/) | Рассчитать конверсию по каналам | 4 платежа по 3 из 9 заявок. Конверсия — 33,3% | [Python](lead-reporting/report.py) · [Excel](lead-reporting/example.xlsx?raw=true) |
| [Поиск по каталогу](catalog-search/) | Найти частые запросы без выдачи | 3 пары синонимов и план A/B-теста | [SQL](catalog-search/zero_results.sql) · [Python](catalog-search/search.py) |

## Запуск

Python 3.12 · [Зависимости](requirements.txt)

```bash
python -m pip install -r requirements.txt
python telecom-churn/churn.py
python ecommerce-analytics/report.py
python lead-reporting/report.py
python catalog-search/search.py
```
