---
title: Friday Code
slug: friday-code
category: orchestration
status: candidate
tags: [coding-agents, multi-agent, git-worktrees, desktop, mcp]
homepage: https://github.com/splashxmoon/friday-code
license: MIT
version_tested:
added: 2026-12-02
review_by: 2027-03-02
summary: Локальное приложение для координации coding-агентов и проверки изменений в отдельных Git worktree.
---

# Friday Code

## Что это

Friday — локальное приложение для работы с установленными coding CLI, включая Claude Code, Codex и OpenCode. Проектный координатор Captain составляет план, распределяет шаги и собирает результаты. Для параллельной работы агентам можно выделять отдельные Git worktree. Документация также описывает роли Crew, запуск по событиям, ревью и подготовку PR. Встроенный агент тоже называется Friday Code и работает с ключом пользователя или локальной моделью.

Локальная версия распространяется под MIT. Friday Team предлагается отдельно как облачная версия для совместной работы. По документации, локальный интерфейс слушает loopback, а внешние coding CLI обращаются к своим поставщикам. Телеметрию самого приложения можно отключить. Для GitHub и обновлений предусмотрены отдельные сетевые обращения.

## Какую проблему решает

Собирает план, сессии агентов, изменения в ветках и результаты проверки в одном интерфейсе. Изоляция изменений в worktree помогает параллельно выполнять независимые части задачи и проверять их перед объединением.

## Как используем

Гипотеза пилота — поручить двум агентам независимые изменения в синтетическом репозитории. Сравнить с ручной координацией тех же CLI и проверить, как Friday связывает план, изменения и результаты тестов. Собственных прогонов пока нет.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-friday-code.md) | Пробовать Friday Code | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Репозиторий и документация](https://github.com/splashxmoon/friday-code).
- [Выпуски](https://github.com/splashxmoon/friday-code/releases).
- [Описание сетевых обращений](https://github.com/splashxmoon/friday-code#privacy-exactly-whats-sent).
- [Реализация телеметрии](https://github.com/splashxmoon/friday-code/blob/main/src/usage.ts).
