---
title: Baserow
slug: baserow
category: tools
status: candidate
tags: [database, no-code, data-backbone, internal-tools, self-hosted]
homepage: https://baserow.io/
license: MIT (open core); commercial premium/enterprise
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Open-core no-code database и data backbone с API, приложениями, автоматизациями и self-hosted deployment.
---

# Baserow

## Что это

No-code платформа для создания баз данных, приложений, автоматизаций и internal tools.
Сочетает spreadsheet-like интерфейс, API-first подход, views, dashboards и AI assistant.
Основные non-premium и non-enterprise функции распространяются под MIT; расширенные
редакции и функции коммерческие. Доступны cloud и self-hosted deployment.

Baserow использует PostgreSQL, но не заменяет автоматически транзакционную модель
прикладной системы. Схему, целостность, миграции и машинные интеграции нужно проверять
отдельно от удобства пользовательского интерфейса.

## Какую проблему решает

Позволяет вести структурированные реестры и рабочие данные без разработки отдельного
admin UI. Даёт командам общий data backbone с правами, представлениями и API, оставляя
self-hosted вариант для закрытого контура.

## Рекомендация презентации

На архитектурных схемах с. 11–12 Baserow обозначен как `data backbone` среди platform
services. В текстовом списке с. 9 его нет, поэтому роль известна только из схемы; конкретные
таблицы, объёмы и границы использования презентация не раскрывает.

## Как используем

Пока не используем. Гипотеза — реестр агентов, моделей и задач с API read/write и ролями
только для нужных workspace. Сравнить с прямым PostgreSQL и admin UI, проверив целостность,
audit, экспорт и поведение при автоматических изменениях.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **Baserow** | Cloud/self-hosted; MIT open core + commercial | No-code data backbone, apps, API и автоматизации | Premium-функции отдельно; не заменяет прикладную data model |
| NocoDB | Cloud/self-hosted; open-source core + enterprise | Табличный UI поверх существующих SQL БД | Проверять лицензию редакции и сложные permissions |
| Airtable | Managed; proprietary | Зрелый collaborative database и экосистема | Внешняя зависимость и ограничения data residency |
| Google Sheets | Managed; proprietary | Минимальный порог совместной работы | Слабее реляционная модель, права и machine workflow |
| PostgreSQL + admin UI | Self-hosted; PostgreSQL License + выбранный UI | Полный контроль схемы, транзакций и запросов | Нужна разработка и поддержка интерфейса |

## Публичные референсы

- [Официальная документация и deployment](https://baserow.io/docs).
- [Репозиторий, возможности и лицензионная модель](https://github.com/baserow/baserow).
- [Пользовательские руководства](https://baserow.io/user-docs).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; документация содержит API и self-hosted сценарии.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-baserow.md) | Пробовать Baserow | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Сайт Baserow](https://baserow.io/).
- [Исходный код](https://github.com/baserow/baserow).
