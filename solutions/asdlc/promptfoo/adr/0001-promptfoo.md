---
id: ADR-promptfoo-0001
title: Пробовать promptfoo
status: proposed
date: 2026-11-25
supersedes:
superseded_by:
---

# ADR-promptfoo-0001: Пробовать promptfoo

## Контекст

Изменения prompts, моделей и RAG сейчас сложно регрессионно проверять. Нужен лёгкий eval
suite для CI и security cases, с явным учётом стоимости и недетерминированности LLM judge.

## Рассмотренные варианты

1. **promptfoo** — быстрый declarative eval/red-team CLI; внешние providers получают данные.
2. **Inspect AI / DeepEval** — Python-ориентированные evaluation frameworks.
3. **Ничего не менять** — ручной просмотр примеров без regression gate.

## Решение

Предлагается versioned eval set на синтетических данных с детерминированными assertions
и отдельными rubric checks. После проверки data flow подключить как ограниченный CI gate.

## Критерии успеха

- `task_success_rate` — измеряется единообразно для каждой проверяемой конфигурации.
- `cost_per_task` и `agent_time_per_task` — включают judge calls.
- `defect_escape_rate` — известные regressions воспроизводятся и ловятся suite.
- Все критичные security cases имеют expected result; закрытые данные не используются.

## Последствия

- Плюсы: MIT, быстрый старт, CI, red teaming и сравнение providers.
- Минусы / риски: LLM-judge variance, ложное ощущение покрытия, стоимость и data flow.
- Что нужно сделать: зафиксировать datasets, thresholds и повторяемость оценок.

## Пересмотр

После пилота и при изменении provider, prompts или модели оценки.
