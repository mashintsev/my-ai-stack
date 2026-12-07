---
title: OpenSpec
slug: openspec
category: asdlc
status: candidate
tags: [spec-driven-development, brownfield, change-management, agent-skills, open-source]
homepage: https://openspec.dev/docs
license: MIT
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Лёгкий iterative spec framework для proposal, specs, design, tasks, implementation и архивирования изменений.
---

# OpenSpec

## Что это

Open-source CLI и agent skills под MIT для согласования требований до кода. Каждое изменение
получает proposal, specs, design и tasks; после реализации change архивируется, а актуальные
specs обновляются. Поддерживает множество coding-агентов и подходит для greenfield и brownfield.

Процесс допускает итеративное редактирование артефактов без жёстких phase gates. Stores для
кросс-репозиторного планирования находятся в beta и не должны считаться стабильной основой
без отдельной проверки. Телеметрия CLI отключается конфигурацией или environment variable.

## Какую проблему решает

Даёт лёгкий слой согласования между chat и реализацией: требования и сценарии остаются в Git,
изменения имеют явный lifecycle, а актуальные specs не заменяются устаревшим описанием в задаче.

## Место в текущем стеке

Работает поверх [Claude Code](../../agents/claude-code/),
[Codex CLI](../../agents/codex-cli/) и [OpenCode](../../agents/opencode/) через skills.
[Spec Kit](../spec-kit/) предлагает более формальные процессы, [BMad Method](../bmad-method/) —
более широкий delivery lifecycle. [Git](../../tools/git/) хранит specs и историю изменений.

## Как используем

Пока не используем. Гипотеза — небольшое brownfield изменение через explore, propose, apply
и archive с ручной проверкой requirements/scenarios. Stores beta не включать в первый пилот;
отключить телеметрию в рабочем контуре.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **OpenSpec** | Local CLI + agent skills; MIT | Низкая ceremony, iterative changes и brownfield | Stores beta; меньше встроенных формальных проверок |
| Spec Kit | Local CLI + agent; MIT | Полный SDD, bug fixing, assessment и quality gates | Больше артефактов и процессной строгости |
| BMad Method | Local method + agents; MIT | Масштабируемый end-to-end процесс и роли | Сложнее освоение; v6/v7 различаются |
| Kiro | Proprietary IDE/service | Интегрированная spec-driven среда | Lock-in на IDE и модели |
| ADR + task templates | Git + любой агент | Простота и привычный процесс | Нет готового change lifecycle и agent commands |

## Публичные референсы

- [Официальная документация и quickstart](https://openspec.dev/docs).
- [Репозиторий, пример workflow и лицензия](https://github.com/Fission-AI/OpenSpec).
- [Собственные live specs проекта как публичный пример](https://github.com/Fission-AI/OpenSpec/tree/main/openspec).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; репозиторий OpenSpec развивается через собственные specs.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-openspec.md) | Пробовать OpenSpec | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Документация](https://openspec.dev/docs).
- [Исходный код](https://github.com/Fission-AI/OpenSpec).

Внешний контекст: [Thoughtworks Technology Radar, Vol. 35](../../../docs/sources/thoughtworks-technology-radar-vol-35.md) — OpenSpec (Trial, № 82). Рекомендации автора не меняют наш статус или результаты.
