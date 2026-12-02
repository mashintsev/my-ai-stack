---
title: Inspect AI
slug: inspect-ai
category: asdlc
status: candidate
tags: [llm-evals, agent-evals, sandbox, coding-evals, open-source]
homepage: https://inspect.aisi.org.uk/
license: MIT
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Открытый Python evaluation framework с datasets, agents, tools, scorers, sandboxes и готовыми benchmarks.
---

# Inspect AI

## Что это

Evaluation framework UK AI Security Institute и Meridian Labs под MIT. Task собирает Dataset,
Solver и Scorer; поддерживаются multi-turn agents, custom/MCP tools, model grading, external
agents и multi-agent primitives. Inspect View и VS Code extension помогают исследовать логи.

Есть коллекция из более чем 200 готовых evaluations и sandbox backends, включая Docker и
Kubernetes. Можно запускать внешние coding-агенты, включая Claude Code и Codex CLI. Sandbox
и scorer нужно выбирать под угрозу: запуск непроверенного кода требует отдельной изоляции,
а model-graded результат не является детерминированной истиной.

## Какую проблему решает

Позволяет строить воспроизводимые agent и coding evaluations, где важны действия, инструменты
и траектория, а не только текст ответа. Даёт единый формат datasets, solvers, scorers и logs
для сравнения моделей и harness.

## Место в текущем стеке

Может оценивать [Claude Code](../../agents/claude-code/),
[Codex CLI](../../agents/codex-cli/) и другие внешние агенты, используя
[Kubernetes](../../tools/kubernetes/) или Docker для sandbox. [Promptfoo](../promptfoo/)
быстрее для declarative YAML и red teaming; Inspect сильнее как программируемый eval runtime.

## Как используем

Пока не используем. Гипотеза — небольшой coding benchmark с фиксированными fixtures,
Docker sandbox, детерминированными tests и отдельным transcript review. Сначала воспроизвести
простой official eval, затем сравнить два harness без закрытых данных и с лимитами стоимости.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **Inspect AI** | Local Python + external sandboxes; MIT | Agent trajectories, external harnesses, scorers и готовые evals | Требует Python и sandbox operations; judge-оценки нестабильны |
| promptfoo | Local CLI/library; MIT | Declarative configs, red teaming и быстрый CI старт | Меньше гибкости для сложных solver/sandbox сценариев |
| DeepEval | Local Python + commercial platform; Apache-2.0 core | Готовые LLM metrics и test framework | Agent sandbox и произвольные trajectories не основной фокус |
| LangSmith | Managed/self-hosted enterprise; proprietary | Evals рядом с tracing и observability | Коммерческие условия и platform dependency |
| Собственные integration tests | Любой CI | Детерминированная проверка результата | Нужно самим строить datasets, transcripts и model scoring |

## Публичные референсы

- [Официальная документация и annotated examples](https://inspect.aisi.org.uk/).
- [Каталог готовых evaluations](https://inspect.aisi.org.uk/evals/).
- [Репозиторий и лицензия](https://github.com/UKGovernmentBEIS/inspect_ai).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; документация содержит benchmark и sandboxed CTF agent.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-inspect-ai.md) | Пробовать Inspect AI | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений и воспроизведения benchmarks нет.

## Ссылки

- [Документация Inspect](https://inspect.aisi.org.uk/).
- [Исходный код](https://github.com/UKGovernmentBEIS/inspect_ai).
