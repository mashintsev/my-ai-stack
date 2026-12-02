---
title: PostgreSQL
slug: postgresql
category: tools
status: candidate
tags: [database, sql, persistence, idp, aipdlc]
homepage: https://www.postgresql.org/
license: PostgreSQL
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Зрелая реляционная СУБД для метаданных, спецификаций, реестров и состояния агентной платформы.
---

# PostgreSQL

## Что это

Open-source объектно-реляционная СУБД с транзакциями ACID, расширяемой моделью
типов, JSONB, репликацией и развитыми механизмами целостности данных. Может
работать self-hosted или как управляемый сервис.

## Какую проблему решает

IDP требуется надёжное хранение метаданных задач, версий спецификаций, политик,
результатов evals и аудиторских связей. PostgreSQL даёт транзакционную модель и
запросы SQL без привязки к конкретному агентному фреймворку.

## Рекомендация whitepaper

Раздел 4.1, с. 72, включает управляемые PostgreSQL/Redis в инфраструктурный
уровень для постоянного хранения. Конкретная схема данных и пороги нагрузки в
документе не заданы.

## Как используем

Пока не используем. Возможный сценарий — системные реестры IDP и состояние
сессий; горячий контекст вынести в Redis, семантический поиск — в отдельное
векторное хранилище или pgvector после сравнения.

## Связь с agent memory

PostgreSQL и pgvector могут быть persistent backend, но ACID-хранение не равно memory
lifecycle. Self-hosted [Mem0](../../frameworks/mem0/) документирует PostgreSQL/pgvector,
а [LangMem](../../frameworks/langmem/) — Postgres Store для постоянной памяти. Транзакционное
состояние платформы следует отделять от производных воспоминаний и их удаления.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение |
|---|---|---|---|
| **PostgreSQL** | Self-hosted / managed; PostgreSQL License | Зрелость, ACID, JSONB, расширения | Требует проектирования HA и масштабирования |
| MySQL | Self-hosted / managed; GPL и commercial | Широкая распространённость и простые OLTP-сценарии | Иная модель расширений и SQL-совместимости |
| CockroachDB | Self-hosted / managed; source-available и commercial | Распределённая SQL-совместимая отказоустойчивость | Сложнее и тяжелее для небольшой IDP |
| SQLite | Встроенная БД; public domain | Минимум эксплуатации для локального пилота | Не подходит для конкурентной распределённой платформы |

## Публичные референсы

- [Официальное описание возможностей](https://www.postgresql.org/about/).
- [Учебное руководство](https://www.postgresql.org/docs/current/tutorial.html).
- [Лицензия PostgreSQL](https://www.postgresql.org/about/licence/).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; публичное руководство указано выше.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-postgresql.md) | Пробовать PostgreSQL | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [AI-Disrupt PDLC whitepaper, раздел 4.1, с. 72](https://aipdlc.ru/documents/ru/whitepaper_full_ru.pdf).
- [Официальная документация](https://www.postgresql.org/docs/).
