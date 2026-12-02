---
title: LangGraph
slug: langgraph
category: orchestration
status: candidate
tags: [agent-orchestration, state-graph, durable-execution, human-in-the-loop, open-source]
homepage: https://docs.langchain.com/oss/python/langgraph/overview
license: MIT (framework); commercial LangSmith
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Низкоуровневый runtime stateful agent graphs с persistence, streaming, human-in-the-loop и явным control flow.
---

# LangGraph

## Что это

Низкоуровневый orchestration framework и runtime для долгих stateful agents. Workflow
описывается графом shared state, nodes и edges; детерминированный код и LLM-driven шаги
можно смешивать. Поддерживаются checkpoints, recovery, streaming и human-in-the-loop.
Framework распространяется под MIT и не требует LangChain.

LangSmith Agent Server, Studio, observability и deployment — отдельные коммерческие
компоненты. Их возможности нельзя приписывать open-source библиотеке без оговорки.

## Какую проблему решает

Даёт явный контроль состояния и переходов в агентной системе, где последовательность
не сводится к одному prompt loop. Позволяет остановить процесс, проверить или изменить
состояние и продолжить после паузы или ошибки.

## Место в текущем стеке

Дополняет [A2A](../../frameworks/a2a-protocol/): LangGraph управляет внутренним workflow,
A2A — взаимодействием независимых агентов. [LangMem](../../frameworks/langmem/) добавляет
долговременную память, [OpenTelemetry](../../frameworks/opentelemetry/) и LangSmith —
разные варианты наблюдаемости. [Temporal](../temporal/) сильнее для общего durable execution.

## Как используем

Пока не используем. Гипотеза — небольшой graph с детерминированной проверкой, LLM-узлом,
checkpoint и ручным approve. Сначала доказать ценность single-agent workflow; multi-agent
вариант добавлять только после измерения стоимости координации.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **LangGraph** | Embedded/self-hosted; MIT, commercial LangSmith | Явный state graph, checkpoints и agent-native HITL | Низкоуровневый; production platform и observability отдельно |
| Temporal | Self-hosted server/Cloud; MIT server | Зрелый durable execution и recovery общих процессов | Agent abstractions и memory нужно строить в activities/workflows |
| CrewAI | Library/self-hosted + AMP; MIT core | Быстрые role-based Crews и высокоуровневые Flows | Меньше низкоуровневого контроля состояния |
| Microsoft Agent Framework | Library/self-hosted + Foundry; MIT | Python/.NET/Go, middleware, graph workflows и OTel | Экосистема и хостинг сильно связаны с Microsoft-стеком |
| Собственный state machine | Собственный код и инфраструктура | Минимальные абстракции и зависимости | Собственные recovery, checkpoints и introspection |

## Альтернативы для оркестрации

- [Google Agent Development Kit](../../frameworks/google-adk/README.md) — Агентные workflow и собственная событийная модель. Сверить семантику восстановления и checkpoints.
- [CrewAI](../../orchestration/crewai/README.md) — Flows и роли для оркестрации групп агентов. Сверить возможность выразить нужные переходы.
- [Temporal](../../orchestration/temporal/README.md) — Долговечное выполнение общего назначения. Модельные вызовы, tools и агентный цикл добавляет приложение.

Связи между компонентами и публичные признаки использования приведены в [обзоре стека](../../../docs/langchain-stack.md).

## Публичные референсы

- [Официальный обзор и quickstart](https://docs.langchain.com/oss/python/langgraph/overview).
- [Persistence и recovery](https://docs.langchain.com/oss/python/langgraph/persistence).
- [Репозиторий и лицензия](https://github.com/langchain-ai/langgraph).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; официальные guides содержат calculator, persistence и HITL.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-langgraph.md) | Пробовать LangGraph | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Документация LangGraph](https://docs.langchain.com/oss/python/langgraph/overview).
- [Публичные case studies LangChain](https://www.langchain.com/customers).
