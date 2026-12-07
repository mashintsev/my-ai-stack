---
title: Temporal
slug: temporal
category: orchestration
status: candidate
tags: [durable-execution, workflows, retries, recovery, agent-orchestration]
homepage: https://docs.temporal.io/
license: MIT (server); commercial Temporal Cloud
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Зрелая durable execution platform для восстанавливаемых workflows, retries и долгих процессов вокруг агентов.
---

# Temporal

## Что это

Durable execution platform: Workflow описывает устойчивую логику, Activities выполняют
операции, Workers обрабатывают задачи, а server восстанавливает выполнение после сбоев.
Temporal возник как fork Uber Cadence; server доступен под MIT, также есть Temporal Cloud.

Temporal не является специализированным agent framework. LLM calls, tool calling и agent
loops реализуются внутри workflows/activities или внешних агентов; состояние памяти и prompts
остаются ответственностью приложения.

## Какую проблему решает

Долгие агентные процессы включают ожидание, retries, внешние API и ручные подтверждения.
Temporal сохраняет историю выполнения и позволяет восстановить процесс без самостоятельного
построения очередей, таймеров и recovery state machine.

## Место в текущем стеке

Может оркестрировать [Claude Agent SDK](../../frameworks/claude-agent-sdk/) или внешние
agent services, а [PostgreSQL](../../tools/postgresql/) использовать как инфраструктурный
backend выбранного deployment. [LangGraph](../langgraph/) даёт более естественный agent
state graph, [OpenClaw Enterprise](../openclaw-enterprise/) управляет agent resources,
но не заменяет durable business workflow.

## Как используем

Пока не используем. Гипотеза — workflow с LLM Activity, идемпотентной записью результата,
таймером ожидания approve и повтором после перезапуска Worker. Сначала проверить determinism,
идемпотентность и рост истории, затем сравнить с LangGraph на том же сценарии.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **Temporal** | Self-hosted/Cloud; MIT server | Зрелый durable execution, retries, timers и recovery | Больше инфраструктуры; agent semantics реализуются отдельно |
| LangGraph | Embedded/self-hosted; MIT, commercial platform | Agent state, checkpoints и human-in-the-loop | Меньше общей workflow-инфраструктуры и языковой зрелости |
| Microsoft Agent Framework | Library/self-hosted + Foundry; MIT | Agent workflows, sessions и middleware | Durable hosting зависит от выбранного extension/инфраструктуры |
| CrewAI | Library/self-hosted + AMP; MIT core | Высокоуровневые Crews/Flows | Не специализированный durable execution server |
| Очередь + собственная БД | Собственная инфраструктура | Минимум новых platform-компонентов | Recovery, replay, timers и наблюдаемость нужно создать самим |

## Публичные референсы

- [Официальная документация Temporal](https://docs.temporal.io/).
- [AI cookbook: agent loops, tools и production patterns](https://docs.temporal.io/ai-cookbook).
- [Server repository, local quickstart и лицензия](https://github.com/temporalio/temporal).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; официальные samples и AI cookbook указаны выше.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-temporal.md) | Пробовать Temporal | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Python samples](https://github.com/temporalio/samples-python).
- [Исходный код server](https://github.com/temporalio/temporal).

Внешний контекст: [Thoughtworks Technology Radar, Vol. 35](../../../docs/sources/thoughtworks-technology-radar-vol-35.md) — Temporal (Trial, № 54). Рекомендации автора не меняют наш статус или результаты.
