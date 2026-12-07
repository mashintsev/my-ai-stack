---
title: cc-skill-usage
slug: cc-skill-usage
category: tools
status: candidate
tags: [claude-code, agent-skills, analytics, local-first]
homepage: https://github.com/FlorianBruniaux/cc-skill-usage
license: MIT
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Локальная ретроспективная статистика фактических вызовов навыков в транскриптах Claude Code.
---

# cc-skill-usage

## Что это

Python CLI читает ранее созданные записи и считает наблюдаемые вызовы инструмента Skill, а не простые упоминания имени навыка в тексте. Отсутствие наблюдаемого вызова не доказывает, что инструкции не использовались; покрытие зависит от формата журнала.

## Какую проблему решает

Решения о поддержке навыков нельзя основывать только на количестве установок или текстовых упоминаний.

## Как используем

Пока не испытывали. Гипотеза: Сравнить статистику на синтетических журналах с ручной разметкой, отдельно проверять пропуски и неподдерживаемые форматы. Собственных результатов нет.

## Альтернативы

[CCBoard](../ccboard/README.md) — общая аналитика; ручной аудит событий; [жизненный цикл навыков](../../practices/agent-skill-lifecycle/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-cc-skill-usage.md) | Проверить на синтетических данных | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Репозиторий](https://github.com/FlorianBruniaux/cc-skill-usage).
- [Документация](https://github.com/FlorianBruniaux/cc-skill-usage/blob/main/README.md).
- [Разбор источника](../../../docs/sources/claude-code-ultimate-guide.md).
