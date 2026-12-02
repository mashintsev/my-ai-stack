---
id: ADR-openspec-0001
title: Пробовать OpenSpec
status: proposed
date: 2026-11-25
supersedes:
superseded_by:
---

# ADR-openspec-0001: Пробовать OpenSpec

## Контекст

Для brownfield-изменений нужны явные требования и обновление актуальных specs, но полный
формальный SDD может быть избыточен. OpenSpec предлагает более лёгкий change lifecycle.

## Рассмотренные варианты

1. **OpenSpec** — iterative specs и archive; меньше формальных gates.
2. **Spec Kit / BMad Method** — больше процессной строгости или end-to-end охвата.
3. **Ничего не менять** — хранить требования только в задачах и chat history.

## Решение

Предлагается пилот одного brownfield change от explore до archive. Stores beta и
дополнительные community schemas не включать; телеметрию отключить.

## Критерии успеха

- `task_success_rate` — не ниже обычного workflow.
- `rework_rate` — ниже baseline благодаря согласованным scenarios.
- `cycle_time` — не увеличивается сверх согласованного process budget.
- После archive актуальные specs и реализация совпадают на всех проверочных сценариях.

## Последствия

- Плюсы: MIT, низкая ceremony, Git artifacts и широкая поддержка агентов.
- Минусы / риски: недостаток gates, beta Stores и расхождение specs с кодом.
- Что нужно сделать: определить минимальный review и проверку актуализации specs.

## Пересмотр

После пилота или при переводе Stores из beta в стабильный статус.
