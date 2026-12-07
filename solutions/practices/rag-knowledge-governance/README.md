---
title: RAG Knowledge Governance
slug: rag-knowledge-governance
category: practices
status: candidate
tags: [knowledge-management, rag, data-quality, access-control]
homepage: https://pragmatic-km-guide.ru/practices/ai-km/gigo-problem.html
license: "Практика; источник CC BY-SA 4.0"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Управление пригодностью корпуса знаний для RAG: владельцы, версии, статус, область действия и права доступа.
---

# RAG Knowledge Governance

## Что это

До индексации отделять утверждённые документы от черновиков и дубликатов, фиксировать источник, действующую версию, область применения и владельца. При retrieval проверять актуальность и права независимо от семантического ранжирования. Устаревание определяется по смыслу и статусу, а не только по возрасту документа.

## Какую проблему решает

Смешение версий инструкций и отсутствие владельцев приводят к правдоподобным, но неприменимым ответам. Проверки контекста после извлечения не заменяют ответственность за исходный корпус.

## Как используем

Гипотеза пилота. На синтетической базе с конкурирующими версиями и разными правами сравнить retrieval без управления корпусом и с управлением. Проверять источники ответов, корректность исторического запроса и исключение недоступных материалов. Собственных результатов нет.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-rag-knowledge-governance.md) | Пробовать RAG Knowledge Governance | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Первоисточник](https://pragmatic-km-guide.ru/practices/ai-km/gigo-problem.html).
- [Разбор Pragmatic KM Guide](../../../docs/sources/pragmatic-km-guide.md).
