---
title: LangSmith
slug: langsmith
category: tools
status: candidate
tags: [observability, evals, deployment, governance]
homepage: https://docs.langchain.com/langsmith/platform-setup
license: Commercial platform
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Платформа LangChain для трассировки, оценки, развёртывания и управления агентами.
---

# LangSmith

## Что это

Платформа объединяет артефакты по агентам и рабочим областям. Для самой платформы документированы Cloud, BYOC и Self-hosted. Вариант размещения Agent Server выбирается отдельно.

## Какую проблему решает

Даёт команде одну точку для сопоставления версии агента, рабочих трасс и результатов регрессионных проверок.

## Как используем

Гипотеза пилота. Разместить синтетические трассы и датасет в тестовой рабочей области. Сверить разграничение доступа и удаление данных в рассматриваемом варианте размещения.

## Альтернативы

- [Langfuse](../../tools/langfuse/README.md) — Self-hosted или облачная трассировка, оценки и управление промптами.
- [Arize Phoenix](../../tools/phoenix/README.md) — Трассировка и эксперименты с OpenTelemetry.
- [Braintrust](../../tools/braintrust/README.md) — Датасеты, эксперименты и анализ продуктивных трасс.
- [Datadog Agent Observability](../../tools/datadog-agent-observability/README.md) — Наблюдаемость с APM. Исполнение и реестр сравниваются отдельными строками.

Связи между компонентами и признаки распространённости альтернатив приведены
в [обзоре стека](../../../docs/langchain-stack.md).

Компоненты платформы

- [LangSmith Agent Server](../../orchestration/langsmith-agent-server/README.md).
- [LangSmith Fleet](../../orchestration/langsmith-fleet/README.md).
- [Managed Deep Agents](../../orchestration/managed-deep-agents/README.md).
- [LangSmith Studio](../../tools/langsmith-studio/README.md).
- [LangSmith Evaluation](../../asdlc/langsmith-evaluation/README.md).
- [LangSmith Observability](../../tools/langsmith-observability/README.md).
- [LangSmith Engine](../../asdlc/langsmith-engine/README.md).
- [LangSmith LLM Gateway](../../tools/langsmith-llm-gateway/README.md).
- [LangSmith Tool Gateway](../../tools/langsmith-tool-gateway/README.md).
- [LangSmith Agent Registry](../../tools/langsmith-agent-registry/README.md).
- [LangSmith Sandboxes](../../tools/langsmith-sandboxes/README.md).

## Адаптация и примеры

См. [заметки об адаптации](adapted/README.md) и [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-langsmith.md) | Пробовать LangSmith | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Официальная документация или репозиторий](https://docs.langchain.com/langsmith/platform-setup).
- [Обзор экосистемы](https://docs.langchain.com/).
- [Режимы развёртывания Agent Server](https://docs.langchain.com/langsmith/deploy-overview).
