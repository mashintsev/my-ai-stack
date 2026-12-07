---
title: Worktree Sweep
slug: wt-sweep
category: tools
status: candidate
tags: [git, worktree, inventory, read-only, macos]
homepage: https://github.com/FlorianBruniaux/wt-sweep
license: FSL-1.1-ALv2 (source-available; будущая Apache-2.0)
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Read-only инвентаризация Git worktrees и отчёт о локальных изменениях, истории и измеренном размере.
---

# Worktree Sweep

## Что это

Rust CLI для macOS готовит локальный отчёт о рабочих копиях, признаках незавершённой работы и ограничениях собранных данных. Не удаляет worktrees; применение операций удаления недоступно. Размер на диске не является оценкой освобождаемого пространства. На сайте указана alpha.3, в Cargo.toml main — 0.1.0-alpha.4; стабильный выпуск не подтверждён.

## Какую проблему решает

После агентных сессий остаются рабочие копии, но чистота ветки и её возраст недостаточны для вывода о сохранности изменений.

## Как используем

Пока не испытывали. Гипотеза: Проверить исключительно на временных синтетических Git-репозиториях. Не сканировать пользовательскую машину, не выполнять удаление. Собственных результатов нет.

## Альтернативы

Штатные команды Git и ручная инвентаризация; [Git](../git/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-wt-sweep.md) | Проверить на синтетических данных | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Репозиторий](https://github.com/FlorianBruniaux/wt-sweep).
- [Документация](https://wt-sweep.bruniaux.com/).
- [Разбор источника](../../../docs/sources/claude-code-ultimate-guide.md).
