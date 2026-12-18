---
title: Fredrin
slug: fredrin
category: orchestration
status: candidate
tags: [coding-agents, git-worktree, kanban, claude-code, codex, mcp, asdlc]
homepage: https://www.fredrin.com/
license: proprietary
version_tested:
added: 2026-12-18
review_by: 2027-03-18
summary: Командная доска для параллельной работы агентов в отдельных Git worktree с согласованием планов и изменений.
---

# Fredrin

## Что это

Fredrin связывает задачу, план, сессию агента, ветку и результаты проверок.
Claude Code или Codex можно запустить на своём компьютере или подключённой
машине. Для облачных запусков Fredrin предлагает отдельную машину на задачу
и оплату моделей по использованию.

## Какую проблему решает

При нескольких параллельных правках приходится сопоставлять терминалы,
ветки, планы и статусы PR. Fredrin собирает эти сведения на карточке задачи
и позволяет отдельно согласовать план и слияние.

## Как используем

**Гипотеза пилота.** Сравнить Fredrin Free с ручным запуском того же агента
в двух Git worktree. Использовать учебный репозиторий и отдельные тестовые
ресурсы для каждой ветки. Проверить возврат задачи после сбоя CI.
Работу в Cloud и передачу фрагментов шагов через Self-healing не включать.

## Адаптация

Изменений нет. См. [adapted/](adapted/).

## Примеры

Собственных примеров пока нет. См. [examples/](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-fredrin.md) | Сравнить Fredrin с ручным управлением параллельными сессиями | proposed |

## Результаты

Нет данных. См. [results.md](results.md).

## Ссылки

- [Разбор продукта и сравнение альтернатив](../../../docs/products/fredrin.md)
- [Первый запуск](https://www.fredrin.com/docs/quickstart)
- [Проверка и слияние](https://www.fredrin.com/docs/board/review)
- [Обработка данных](https://www.fredrin.com/privacy)
- [Тарифы](https://www.fredrin.com/pricing)
