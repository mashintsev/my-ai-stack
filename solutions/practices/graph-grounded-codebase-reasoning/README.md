---
title: Graph-grounded codebase reasoning
slug: graph-grounded-codebase-reasoning
category: practices
status: candidate
tags: [technology-radar, agent-engineering]
homepage: https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf
license: "Практика, отдельная лицензия не указана"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Обоснование анализа кода структурным графом связей.
---

# Graph-grounded codebase reasoning

## Что это

Обоснование анализа кода структурным графом связей. Сформулировано по описанию практики в Radar.

## Какую проблему решает

Задача: сравнение точности поиска зависимостей. Без специализированного подхода остаётся вариант: текстовый поиск.

## Как используем

Гипотеза пилота: сравнение точности поиска зависимостей. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-graph-grounded-codebase-reasoning.md) | Пробовать Graph-grounded codebase reasoning | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Graph-grounded codebase reasoning — первоисточник](https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf).
- [Thoughtworks Technology Radar, Vol. 35, позиция 12 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).

### Граница графового подхода

[Ontology-based RAG](../ontology-based-rag/README.md) охватывает связи корпоративных сущностей и документов, а не только структуру исходного кода. Граф, выводимый из синтаксиса, отличается от графа, извлечённого LLM; ни один подход не гарантирует полноту данных.

Источник: [Pragmatic KM Guide](../../../docs/sources/pragmatic-km-guide.md).
