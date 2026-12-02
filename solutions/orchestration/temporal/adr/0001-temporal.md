---
id: ADR-temporal-0001
title: Пробовать Temporal
status: proposed
date: 2026-11-25
supersedes:
superseded_by:
---

# ADR-temporal-0001: Пробовать Temporal

## Контекст

Долгие агентные процессы требуют retries, таймеров и восстановления после сбоев. Собственная
комбинация очереди и БД дублирует механизмы durable execution, но Temporal добавляет
отдельную платформу и ограничения на workflow code.

## Рассмотренные варианты

1. **Temporal** — зрелый durable execution; agent semantics нужно реализовать.
2. **LangGraph** — проще начать с agent state, но меньше общей workflow-инфраструктуры.
3. **Ничего не менять** — оставить ручные retries и восстановление.

## Решение

Предлагается сравнительный recovery-пилот Temporal и LangGraph на одном процессе с
внешним вызовом, задержкой и ручным approve. Production-adoption не предполагается заранее.

## Критерии успеха

- `task_success_rate` — 100% завершения управляемых recovery-сценариев без дублирования эффектов.
- `human_interventions` — не выше baseline после сбоев Worker.
- `agent_time_per_task` — измерено включая ожидание и повторы.
- `cost_per_task` — учитывает повторные LLM calls и эксплуатацию platform.

## Последствия

- Плюсы: восстановление, retries, timers, наблюдаемая история и зрелость.
- Минусы / риски: determinism, идемпотентность, server operations и объём истории.
- Что нужно сделать: написать failure matrix и идемпотентные Activities.

## Пересмотр

После сравнительного пилота либо при невозможности выполнить требования determinism.
