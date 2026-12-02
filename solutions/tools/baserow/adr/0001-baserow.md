---
id: ADR-baserow-0001
title: Пробовать Baserow
status: proposed
date: 2026-11-25
supersedes:
superseded_by:
---

# ADR-baserow-0001: Пробовать Baserow

## Контекст

Для реестров агентов и задач нужен структурированный data backbone с человеческим UI и API.
Чистый PostgreSQL требует admin interface, а внешний no-code сервис подходит не каждому контуру.

## Рассмотренные варианты

1. **Baserow** — self-hosted open-core database/apps; premium-функции и data model ограничения.
2. **NocoDB / PostgreSQL + admin UI** — табличный UI либо полный контроль схемы.
3. **Ничего не менять** — файлы и таблицы без единого machine-readable реестра.

## Решение

Предлагается пилот self-hosted реестра с API и ограниченными workspace permissions.
Прикладной источник истины не переносить до проверки целостности и экспорта.

## Критерии успеха

- `task_success_rate` — все API CRUD, export/restore и permission acceptance-тесты пройдены.
- `human_interventions` — ручные операции поддержки реестра измерены относительно admin UI baseline.
- `cycle_time` — время создания и изменения реестра сопоставлено с разработкой admin UI.
- Негативные тесты не дают записи вне разрешённой workspace; восстановление подтверждено.

## Последствия

- Плюсы: быстрый UI, self-hosted вариант, API и MIT open-core.
- Минусы / риски: редакционные ограничения, согласованность схемы, аудит и миграции.
- Что нужно сделать: определить data model, роли, backup и критерии машинной интеграции.

## Пересмотр

После пилота или при необходимости premium/enterprise-функций.
