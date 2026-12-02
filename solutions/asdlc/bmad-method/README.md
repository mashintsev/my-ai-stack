---
title: BMad Method
slug: bmad-method
category: asdlc
status: candidate
tags: [aidd, agile, planning, architecture, agent-skills, delivery-workflow]
homepage: https://github.com/bmad-code-org/BMAD-METHOD
license: MIT (code; trademarks separate)
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Открытая agile AiDD-методика с адаптируемой глубиной планирования, специализированными ролями и delivery workflows.
---

# BMad Method

## Что это

Agile AI Driven Development методика и набор agent workflows для пути от идеи или change
request до реализации. Делает решения явными, сохраняет контекст и масштабирует глубину
процесса: небольшие изменения идут сразу в build, сложные получают planning и architecture.
Код распространяется под MIT; trademarks регулируются отдельно.

На дату добавления stable-линия — v6.12, а v7 находится в preview alpha с возможными
breaking changes. Карточка описывает обе линии как разные состояния, но для воспроизводимого
пилота выбирается stable v6.12, а не смешение их skills и документации.

## Какую проблему решает

Помогает сохранить продуктовые и технические решения между этапами, подключая специализированные
perspectives для product, architecture, UX, development и testing. Даёт более полный delivery
процесс, чем набор prompts только для генерации кода.

## Место в текущем стеке

Может работать поверх существующего coding-agent и [Git](../../tools/git/), а её briefs,
specs и architecture передаются в уже принятый workflow. [Spec Kit](../spec-kit/) и
[OpenSpec](../openspec/) более сфокусированы на spec/change process;
[promptfoo](../promptfoo/) и [Inspect AI](../inspect-ai/) добавляют независимые evals.

## Как используем

Пока не используем. Гипотеза — одна средняя feature на stable v6.12 с явным выбором planning
path и сравнением с лёгким OpenSpec workflow. V7 preview не использовать для командного
пилота; дополнительные modules подключать только по необходимости.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **BMad Method** | Local installed method + agents; MIT | End-to-end AiDD, роли и правильный размер процесса | Сложнее освоение; v6 stable и v7 preview несовместимы по сценариям |
| Spec Kit | Local CLI + agent; MIT | Формальный SDD, convergence, bug/assessment flows | Более жёсткие артефакты и меньше product/agile охвата |
| OpenSpec | Local CLI + skills; MIT | Лёгкие iterative specs и brownfield | Меньше end-to-end ролей и delivery guidance |
| Собственные agent skills | Любой harness + Git | Точное соответствие процессу команды | Нужно создать и поддерживать методику и workflows |
| Kiro | Proprietary IDE/service | Интегрированный spec-to-code сценарий | Меньше переносимости и широты agile-процесса |

## Публичные референсы

- [Репозиторий, stable/preview статус и руководства](https://github.com/bmad-code-org/BMAD-METHOD).
- [Stable v6.12 branch](https://github.com/bmad-code-org/BMAD-METHOD/tree/V6.12).
- [Организация BMad и связанные проекты](https://github.com/bmad-code-org).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; официальные guides описывают новый проект и existing codebase.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-bmad-method.md) | Пробовать BMad Method | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Исходный код и лицензия](https://github.com/bmad-code-org/BMAD-METHOD).
- [Документация stable-линии](https://github.com/bmad-code-org/BMAD-METHOD/tree/V6.12).
