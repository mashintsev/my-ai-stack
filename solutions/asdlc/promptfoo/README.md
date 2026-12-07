---
title: promptfoo
slug: promptfoo
category: asdlc
status: candidate
tags: [llm-evals, agent-evals, red-teaming, ci-cd, rag, open-source]
homepage: https://www.promptfoo.dev/
license: MIT
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: MIT CLI и library для evals и red teaming prompts, RAG и agents с assertions и CI/CD-интеграцией.
---

# promptfoo

## Что это

Open-source CLI и library под MIT для автоматических evaluations и red teaming LLM apps.
Declarative config сочетает prompts, providers, test cases и assertions; поддерживает сравнение
моделей, RAG и agent workflows, просмотр результатов и запуск в CI/CD. Проект входит в OpenAI,
но остаётся open source под MIT.

Runner выполняется локально, однако внешний model provider получает prompts и test data.
«Локальный eval» не следует описывать как автоматическую гарантию того, что данные не покидают
машину; это зависит от выбранного provider и red-team target.

## Какую проблему решает

Переводит изменения prompt, model, RAG или agent trajectory из ручного просмотра примеров
в повторяемый regression suite. Позволяет блокировать деградации в CI и заранее проверять
security failure modes.

## Место в текущем стеке

Может сравнивать модели, доступные через [LiteLLM](../../frameworks/litellm/), и агентов на
[Claude Code](../../agents/claude-code/) или других harness через соответствующие integrations.
[Inspect AI](../inspect-ai/) предлагает более расширяемый Python evaluation framework;
[OpenTelemetry](../../frameworks/opentelemetry/) наблюдает runtime, но не заменяет eval dataset.

## Как используем

Пока не используем. Гипотеза — небольшой versioned eval set для критичного agent workflow
с детерминированными assertions, отдельными LLM-rubric проверками и security cases.
Сначала сухой прогон на синтетических данных и проверка provider data flow, затем CI gate.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **promptfoo** | Local CLI/library + optional services; MIT | Быстрый YAML/CLI старт, red teaming и CI | LLM-оценки недетерминированы; provider получает данные |
| Inspect AI | Local Python framework + sandboxes; MIT | Agent/coding evals, external agents и расширяемые scorers | Больше Python-кода и инфраструктуры sandbox |
| DeepEval | Local Python framework + commercial platform; Apache-2.0 core | Метрики и pytest-подобный LLM testing | Нужно проверять конкретные метрики и зависимости judge |
| LangSmith | Managed/self-hosted enterprise; proprietary | Tracing, datasets, evals и observability в одной платформе | Коммерческая платформа и привязка к экосистеме |
| Ручной review | Любой процесс | Гибкая экспертная оценка | Плохо воспроизводится и не масштабируется как regression gate |

## Публичные референсы

- [Getting started и примеры prompt/model/RAG/agent evals](https://www.promptfoo.dev/docs/getting-started/).
- [Red teaming quickstart](https://www.promptfoo.dev/docs/red-team/quickstart/).
- [Репозиторий, лицензия и примеры](https://github.com/promptfoo/promptfoo).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; официальный репозиторий содержит готовые examples для CI и evals.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-promptfoo.md) | Пробовать promptfoo | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Документация](https://www.promptfoo.dev/docs/intro/).
- [Примеры](https://github.com/promptfoo/promptfoo/tree/main/examples).

Внешний контекст: [Thoughtworks Technology Radar, Vol. 35](../../../docs/sources/thoughtworks-technology-radar-vol-35.md) — Promptfoo (Trial, № 110). Рекомендации автора не меняют наш статус или результаты.
