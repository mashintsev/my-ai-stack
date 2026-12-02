---
title: CrewAI
slug: crewai
category: orchestration
status: candidate
tags: [multi-agent, workflows, crews, flows, human-in-the-loop, open-source]
homepage: https://docs.crewai.com/
license: MIT (framework); commercial AMP
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Python framework для role-based Crews и event-driven Flows с tools, memory, checkpointing и MCP/A2A.
---

# CrewAI

## Что это

Open-source Python framework под MIT для multi-agent automation. Crews описывают роли,
цели и задачи автономных агентов; Flows задают event-driven workflow, состояние, branching
и детерминированный код. Поддерживаются tools, memory, structured outputs, checkpointing,
MCP/A2A и human input.

CrewAI AMP Suite — отдельный коммерческий control plane с deployment, observability,
governance и поддержкой. Наличие AMP не означает, что эти функции входят в OSS framework.

## Какую проблему решает

Позволяет быстро собрать команду специализированных агентов и ограничить автономность
явным процессом. Подходит для прототипа, который постепенно обрастает детерминированными
шагами и human review без полного перехода на низкоуровневый state graph.

## Место в текущем стеке

Использует [MCP](../../frameworks/model-context-protocol/) и
[A2A](../../frameworks/a2a-protocol/) как интеграционные протоколы, а не заменяет их.
[LangGraph](../langgraph/) даёт более низкоуровневый контроль, [Temporal](../temporal/) —
durable execution. Телеметрию можно сопоставлять с [OpenTelemetry](../../frameworks/opentelemetry/).

## Как используем

Пока не используем. Гипотеза — один Flow с детерминированными входом/выходом и одной Crew
для исследования, обязательным human review и отключённой необязательной телеметрией.
Начинать с single-agent результата; не создавать роли только ради multi-agent архитектуры.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **CrewAI** | Library/self-hosted + AMP; MIT core | Простые Crews, гибкие Flows и быстрый Python-старт | Автономные роли сложнее предсказывать; enterprise-функции в AMP |
| LangGraph | Embedded/self-hosted; MIT, commercial platform | Явный state graph, persistence и низкоуровневый контроль | Больше кода и архитектурных решений |
| Microsoft Agent Framework | Library/self-hosted + Foundry; MIT | Multi-language, graph workflows, middleware и OTel | Более широкий framework и привязка к Microsoft-экосистеме |
| Temporal | Self-hosted/Cloud; MIT server | Доказанный durable execution и recovery | Нет готовых role-based agent abstractions |
| OpenAI Agents SDK | Embedded SDK; MIT | Простые agents, handoffs и guardrails | Меньше высокоуровневого workflow/control plane |

## Публичные референсы

- [Официальная документация](https://docs.crewai.com/).
- [Репозиторий, quickstart и лицензия](https://github.com/crewAIInc/crewAI).
- [Официальные примеры CrewAI](https://github.com/crewAIInc/crewAI-examples).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; публичный репозиторий содержит сценарии Crews, Flows и human input.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-crewai.md) | Пробовать CrewAI | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Документация](https://docs.crewai.com/).
- [Исходный код](https://github.com/crewAIInc/crewAI).
