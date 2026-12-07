---
title: CC-Sessions
slug: cc-sessions
category: tools
status: candidate
tags: [claude-code, session-history, search, local-first]
homepage: https://github.com/FlorianBruniaux/cc-sessions
license: MIT
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: CLI для локального поиска и просмотра истории сессий Claude Code.
---

# CC-Sessions

## Что это

CC-Sessions индексирует существующие локальные записи Claude Code и поддерживает поиск, просмотр метаданных и анализ истории. Это узкий инструмент поиска, не агентная память с гарантированной актуальностью.

## Какую проблему решает

Сложно найти источник ранее принятого решения в большом наборе сессий.

## Как используем

Пока не испытывали. Гипотеза: Проверить поиск на синтетических транскриптах с заранее известными совпадениями, без возобновления чужих сессий и без чтения рабочих журналов. Собственных результатов нет.

## Альтернативы

[CCBoard](../ccboard/README.md) — более широкий интерфейс; ручной поиск в разрешённых файлах.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-cc-sessions.md) | Проверить на синтетических данных | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Репозиторий](https://github.com/FlorianBruniaux/cc-sessions).
- [Документация](https://github.com/FlorianBruniaux/cc-sessions/blob/main/README.md).
- [Разбор источника](../../../docs/sources/claude-code-ultimate-guide.md).
