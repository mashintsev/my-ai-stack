---
title: Ontology-based RAG
slug: ontology-based-rag
category: practices
status: candidate
tags: [rag, knowledge-graph, ontology, retrieval]
homepage: https://pragmatic-km-guide.ru/practices/ai-km/ontology-graph-rag.html
license: "Практика; источник CC BY-SA 4.0"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Гибридный retrieval по текстам и типизированным связям сущностей для вопросов о нескольких документах.
---

# Ontology-based RAG

## Что это

Онтология задаёт типы сущностей и допустимые отношения; граф обеспечивает обход связей, а текстовые фрагменты остаются источниками для проверки. GraphRAG — семейство методов, а не синоним ручной онтологии или конкретного продукта Microsoft.

## Какую проблему решает

Векторная близость не выражает направление и тип связи. Граф помогает при вопросах о зависимостях, но неполный или неверный граф даёт неверный ответ.

## Как используем

Гипотеза пилота. На синтетической модели сервисов и документов проверить одношаговый поиск и вопросы о зависимостях; сравнить векторный и гибридный варианты на одинаковых источниках. Собственных результатов нет.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-ontology-based-rag.md) | Пробовать Ontology-based RAG | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Первоисточник](https://pragmatic-km-guide.ru/practices/ai-km/ontology-graph-rag.html).
- [Разбор Pragmatic KM Guide](../../../docs/sources/pragmatic-km-guide.md).
