---
title: Deep Agents
slug: deepagents
category: frameworks
status: candidate
tags: [agent-harness, langgraph, persistence, subagents, filesystem, open-source]
homepage: https://github.com/langchain-ai/deepagents
license: MIT
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: MIT agent harness поверх LangGraph с persistence, subagents, filesystem, context management и skills.
---

# Deep Agents

## Что это

Open-source agent harness под MIT с настройками для long-horizon задач. Построен на
LangGraph и включает planning, subagents с изолированным контекстом, filesystem backends,
shell, context offload, persistent memory, human-in-the-loop, skills и MCP tools.
Deep Agents Code — отдельная готовая terminal-поверхность coding-agent, а не вся библиотека.

Модель можно менять через LangChain-compatible providers. Официальная security-модель —
«trust the LLM»: агент может всё, что разрешают инструменты, поэтому границы должны
находиться в sandbox и tool permissions, а не в инструкции модели.

## Какую проблему решает

Даёт готовый программируемый harness без самостоятельной сборки planning, context
management, subagents и persistence. Позволяет начать с opinionated defaults и заменять
отдельные компоненты без fork.

## Рекомендация презентации

На с. 13 презентации «Платформа мультиагентной разработки» DeepAgents назван альтернативным
runtime для долгих фоновых сессий с собственным хранилищем состояния. Документ отдельно
предупреждает, что механика живого статуса для него беднее, чем у основного Claude Code.
Это сценарий внедрения автора презентации, а не наш результат.

## Как используем

Пока не используем. Гипотеза — долгий background agent с persistent store, ограниченным
sandbox и явным recovery после перезапуска. Сравнить с Claude Agent SDK и чистым LangGraph
на одном workflow, не перенося доверие к модели на выполнение команд.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **Deep Agents** | Embedded/self-hosted; MIT | Готовый harness, persistence, subagents и filesystem | Opinionated defaults; security зависит от sandbox/tools |
| LangGraph | Embedded/self-hosted; MIT, commercial platform | Полный контроль state graph и control flow | Больше кода для harness-функций |
| Claude Agent SDK | Embedded SDK + cloud models; commercial terms | Coding tools, hooks, sessions и MCP | Provider lock-in и commercial conditions |
| Microsoft Agent Framework | Library/self-hosted + Foundry; MIT | Python/.NET/Go, middleware и graph workflows | Go preview; больше архитектурных решений |
| goose | Local agent/ACP backend; Apache-2.0 | Готовый агент, MCP/ACP и local models | oi-kit alpha; свой integration контур |

## Альтернативы для агентного harness

- [Claude Agent SDK](../../frameworks/claude-agent-sdk/README.md) — Готовый harness с инструментами Claude. Учитывать привязку к модели и артефактам сессии.
- [OpenAI Agents SDK](../../frameworks/openai-agents-sdk/README.md) — Агентный SDK с handoffs и guardrails. Планирование и файловый контекст нужно спроектировать для своего сценария.
- [CrewAI](../../orchestration/crewai/README.md) — Удобен для ролей, совместной работы агентов и Flows. Структура состояния и способ задания шагов отличаются.
- [Google Agent Development Kit](../../frameworks/google-adk/README.md) — Собирает агента и его инструменты в коде, поддерживает workflow и локальную отладку. Интеграции и состояние потребуют адаптации.

Связи между компонентами и публичные признаки использования приведены в [обзоре стека](../../../docs/langchain-stack.md).

## Публичные референсы

- [Репозиторий, quickstart и security policy](https://github.com/langchain-ai/deepagents).
- [Официальная документация Deep Agents](https://docs.langchain.com/oss/python/deepagents/overview).
- [Примеры агентов и паттернов](https://github.com/langchain-ai/deepagents/tree/main/examples).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; официальные examples указаны выше.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-deepagents.md) | Пробовать Deep Agents | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Исходный код и лицензия](https://github.com/langchain-ai/deepagents).
- [LangGraph как нижележащий runtime](../../orchestration/langgraph/).

Внешний контекст: [Thoughtworks Technology Radar, Vol. 35](../../../docs/sources/thoughtworks-technology-radar-vol-35.md) — Deep Agents (Trial, № 106). Рекомендации автора не меняют наш статус или результаты.
