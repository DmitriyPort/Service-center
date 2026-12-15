# Система учёта заявок сервисного центра по ремонту техники

Учебный прототип на Python 3.10+ и SQLite.

## Запуск
Из корня проекта: `python -m app.main`

## Установка и тесты
`pip install -r requirements.txt`
`python -m pytest -q`

В первом запуске создаётся `service_center.db`.

## Состав
`app/models` — модели; `app/services` — бизнес-логика; `app/repositories` — SQLite;
`app/ui` — консольное меню; `app/reports` — экспорт CSV; `tests` — тесты;
`docs` — техническое задание и UML.
