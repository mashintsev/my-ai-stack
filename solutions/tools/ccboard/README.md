---
title: CCBoard
slug: ccboard
category: tools
status: candidate
tags: [observability, claude-code, analytics, local-first, finops]
homepage: https://github.com/FlorianBruniaux/ccboard
license: MIT (LICENSE и Cargo.toml; сайт дополнительно упоминает Apache-2.0, отдельно не подтверждено)
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Локальная TUI/Web-панель мониторинга Claude Code: сессии, расход, статистика и история.
---

# CCBoard

## Что это

CCBoard читает локальные журналы Claude Code, отображает метаданные сессий и оценку расходов; документированы терминальный и веб-интерфейсы и SQLite-кэш. Сайт показывает 0.22.0, а Cargo.toml основной ветки на дату проверки — 0.25.0; последнюю стабильную версию отдельно не устанавливали. Оценки расходов не равны счетам поставщика.

## Какую проблему решает

Нужна видимость локальных сессий без отправки истории в отдельную внешнюю систему.

## Как используем

Пока не испытывали. Гипотеза: Сравнить отчёт на синтетических журналах с ручной сверкой. Не читать рабочие транскрипты и не активировать функции редактирования конфигурации. Собственных результатов нет.

## Альтернативы

[CC-Sessions](../cc-sessions/README.md) — поиск истории; [Langfuse](../langfuse/README.md) — наблюдаемость приложений; ручной подсчёт.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-ccboard.md) | Проверить на синтетических данных | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Репозиторий](https://github.com/FlorianBruniaux/ccboard).
- [Документация](https://ccboard.bruniaux.com/).
- [Разбор источника](../../../docs/sources/claude-code-ultimate-guide.md).
