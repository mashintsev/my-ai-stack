---
title: Microsoft GraphRAG
slug: microsoft-graphrag
category: frameworks
status: candidate
tags: [rag, knowledge-graph, retrieval, research]
homepage: https://github.com/microsoft/graphrag
license: "MIT"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Исследовательская реализация графового RAG с построением индекса и формированием контекста для вопросов.
---

# Microsoft GraphRAG

## Что это

Официальный репозиторий описывает модульную систему графового retrieval из неструктурированных текстов. README предупреждает о стоимости индексации и о режиме сопровождения: новые функции и PR в основном не принимаются, возможны исправления и обновления зависимостей.

## Какую проблему решает

Предоставляет отдельный вариант извлечения связанной информации для сравнения с векторным RAG; граф, извлечённый моделью, не эквивалентен заданной бизнес-онтологии.

## Как используем

Гипотеза пилота. Пилот на синтетических документах с известными сущностями и связями; сравнить качество и стоимость с векторным retrieval. Собственных результатов нет.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-microsoft-graphrag.md) | Пробовать Microsoft GraphRAG | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Первоисточник](https://github.com/microsoft/graphrag).
- [Разбор Pragmatic KM Guide](../../../docs/sources/pragmatic-km-guide.md).
