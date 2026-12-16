# Ксения Шаухина · Аналитик данных

Ищу стажировку в аналитике данных. Пишу запросы на SQL, автоматизирую отчёты на Python и планирую A/B-тесты.

**Инструменты** · Python, SQL, SQLite, pandas, scikit-learn, Excel

## Прогноз оттока при лимите в 100 звонков

[Разбор модели](telecom-churn/README.md) · [Python](telecom-churn/churn.py) · [SQL](telecom-churn/rates.sql) · [Результаты](telecom-churn/README.md#результат)

В учебном проекте сравнила отток по тарифам и разобрала, почему вывод меняется при разделении абонентов по стажу. Обучила логистическую регрессию для прогноза на 30 дней. В первой сотне по риску оказалось **46 будущих отключений** при ожидании **15,1** для случайной сотни.

## Прикладные кейсы

| Задача | Что сделала | Материалы |
|---|---|---|
| [Продажи интернет-магазина](ecommerce-analytics/README.md#результат) | Нашла причину двойного учёта выручки при частичных возвратах. Добавила независимую сверку и воронку по устройствам. | [Расчёт](ecommerce-analytics/revenue.sql) · [Сверка](ecommerce-analytics/control.sql) · [Воронка](ecommerce-analytics/funnel.sql) |
| [Отчёт по рекламе сайта услуг](lead-reporting/README.md#результат) | Объединила заявки сайта с платежами CRM. Разделила количество платежей и число оплаченных заявок в отчёте по каналам. | [Python](lead-reporting/report.py) · [Скачать Excel](lead-reporting/example.xlsx?raw=true) |
| [Поиск по каталогу](catalog-search/README.md#результат) | Выявила запросы с пустой выдачей, подобрала синонимы по повторным поискам и подготовила план проверки гипотезы. | [SQL](catalog-search/zero_results.sql) · [Словарь](catalog-search/synonyms.csv) · [План теста](catalog-search/README.md#план-ab-теста) |

## Данные

Для публикации я воспроизвела расчёты на синтетических данных. Все числа в репозитории относятся к этим наборам. Исходные записи и генератор доступны вместе с кодом.

## Запуск

После клонирования откройте корень репозитория. Проверено на Python 3.12. SQLite входит в стандартную библиотеку Python.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python telecom-churn/churn.py
python ecommerce-analytics/report.py
python lead-reporting/report.py
python catalog-search/search.py
```

В PowerShell создайте окружение командой `py -3.12 -m venv .venv` и активируйте через `.\.venv\Scripts\Activate.ps1`. Остальные команды совпадают.

Каждый запуск включает проверки через `assert`. Запускайте без флага `-O`. Базы создаются в памяти. Файл Excel перезаписывается при каждом запуске и исключён из Git. Установка Excel для расчёта не нужна.
