---
id: ADR-langmem-0001
title: Пробовать LangMem
status: proposed
date: 2026-11-25
supersedes:
superseded_by:
---

# ADR-langmem-0001: Пробовать LangMem

## Контекст

Для LangGraph-сценариев нужна долговременная память с контролем над схемой и моментом
извлечения. Готовый memory service может быть избыточен, а собственные prompts и Store
потребуют повторной реализации consolidation и memory tools.

## Рассмотренные варианты

1. **LangMem** — гибкие primitives и LangGraph integration; operations остаются на нас.
2. **Mem0 / Graphiti** — более готовый сервис либо temporal graph.
3. **Ничего не менять** — использовать только checkpointing и обычный RAG.

## Решение

Предлагается пилот LangMem с persistent Postgres Store и background manager.
InMemoryStore использовать только для локальной проверки, не как доказательство persistence.

## Критерии успеха

- `task_success_rate` — выше baseline без долговременной памяти на memory-dependent задачах.
- `cost_per_task` и `tokens_per_task` — включают hot-path и background обработку.
- `human_interventions` — учитывает удаление и исправление неверных записей.
- Данные сохраняются после рестарта; все isolation/deletion тесты проходят.

## Последствия

- Плюсы: MIT, контроль памяти, persistent backends, совместимость с LangGraph.
- Минусы / риски: собственная схема и operations, LLM-ошибки и дополнительная стоимость.
- Что нужно сделать: определить namespace, retention и набор качественных memory evals.

## Пересмотр

После пилота или при изменении LangGraph Store и совместимости persistent backends.
