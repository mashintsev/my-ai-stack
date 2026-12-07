---
title: CAFE(S)
slug: cafes
category: practices
status: candidate
tags: [context-engineering, agent-evals, context-review]
homepage: https://research.google/pubs/cafes-your-agent-is-only-as-good-as-its-context/
license: Методика, отдельная лицензия не подтверждена
version_tested:
added: 2026-12-02
review_by: 2027-03-02
summary: Методика диагностики качества контекста AI-агентов по пяти свойствам.
---

# CAFE(S)

## Что это

CAFE(S) помогает проверять уже собранный контекст по пяти свойствам.

- **Clarity** — цель, ограничения и критерии приёмки понятны.
- **Actionability** — информации и доступных действий хватает для выполнения задачи.
- **Fidelity** — сведения достоверны и актуальны.
- **Efficiency** — объём и детализация соразмерны задаче.
- **Security** — выдача контекста и работа с ним соблюдают границы доступа и доверия.

Авторы определяют признаки качества. Команда сама выбирает архитектуру поиска и способ измерения результата.

## Какую проблему решает

Помогает разбирать сбой агента, когда задание двусмысленно, материалы устарели или важные сведения теряются в лишних данных.

## Как используем

Гипотеза пилота — применять пять вопросов при ревью пакета контекста для coding-агента. Сравниваем один набор задач с исходным и пересмотренным контекстом при одинаковых модели и инструментах. Собственных измерений пока нет.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-cafes.md) | Пробовать CAFE(S) | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Аннотация авторов и библиография](https://research.google/pubs/cafes-your-agent-is-only-as-good-as-its-context/).
- [Публикация DX](https://getdx.com/research/cafe-s-your-agent-is-only-as-good-as-its-context/).
- [Разбор программы Atlassian](../../../docs/sources/atlassian-state-of-ai-sdlc.md).

- Смежная практика — [Context Engineering](../context-engineering/README.md): управление составом входных данных; CAFE(S) остаётся способом оценки их качества.

### Связь с управлением знаниями

Fidelity и Security проверяются в уже выбранном контексте; предварительное управление источниками, в том числе актуальностью и правами доступа, относится к [RAG Knowledge Governance](../rag-knowledge-governance/README.md).

Источник: [Pragmatic KM Guide](../../../docs/sources/pragmatic-km-guide.md).
