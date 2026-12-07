---
title: Agent-ready ADR governance
slug: agent-ready-adr
category: practices
status: candidate
tags: [adr, docs-as-code, architecture, asdlc]
homepage: https://pragmatic-km-guide.ru/practices/knowledge-registration/registration/architecture.html
license: "Практика; источник CC BY-SA 4.0"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Управление архитектурными решениями как версионированным контекстом для агентов с отдельными проверками соблюдения.
---

# Agent-ready ADR governance

## Что это

ADR хранит причины, варианты, последствия и статус решения. Для retrieval нужны стабильный ID, область применения, актуальность, связи замещения и способ подтверждения. Краткие правила агента отражают действующие решения, а обязательные ограничения проверяются тестами или линтерами. Docs-as-Code связывает изменение кода с актуализацией документации; авточерновик ADR сам по себе не принятие.

## Какую проблему решает

Общие инструкции без истории замещения и границ действия могут приводить к повторному принятию отклонённых решений или применению правила не к тому модулю.

## Как используем

Гипотеза пилота. На синтетическом репозитории сформировать несколько принятых, предложенных и заменённых ADR. Оценить выбор релевантных действующих решений агентом и проверку согласованности изменений. Собственных результатов нет.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-agent-ready-adr.md) | Пробовать Agent-ready ADR governance | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Первоисточник](https://pragmatic-km-guide.ru/practices/knowledge-registration/registration/architecture.html).
- [Разбор Pragmatic KM Guide](../../../docs/sources/pragmatic-km-guide.md).
- [MADR](https://adr.github.io/madr/).
- [AI in SDLC](https://pragmatic-km-guide.ru/practices/ai-km/ai-in-sdlc.html).
- [Демонстрация ADR review](https://github.com/shinglyu/ai-adr-review-demo).
