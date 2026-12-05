---
title: TestMu AI Agent Assurance (Rook)
slug: testmu-agent-assurance
category: asdlc
status: candidate
tags: [agent-evals, evidence, tool-use, ci]
homepage: https://www.testmuai.com/support/docs/agent-assurance-technical-security/
license: Проприетарный коммерческий продукт
version_tested:
added: 2026-12-04
review_by: 2027-03-04
summary: Проверка функционального поведения агентов через Rook CLI с вердиктами и доказательствами действий.
---

# TestMu AI Agent Assurance (Rook)

## Что это

Rook использует контекст агента для подготовки сценариев и оценивает критерии по наблюдаемым результатам исполнения. CLI хранит артефакты локально, документация также описывает внешний сервис модели и размещённую историю. Условия зависят от режима запуска и тарифа.

## Какую проблему решает

Помогает проверить, что агент действительно выполнил обещанное действие, и зафиксировать, когда необходимого доказательства нет.

## Как используем

Гипотеза пилота. Проверить агента на заглушках и сверить вердикты с эталонным журналом безопасных операций. Собственных прогонов пока нет.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-testmu-agent-assurance.md) | Пробовать TestMu AI Agent Assurance (Rook) | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Документация поставщика](https://www.testmuai.com/support/docs/agent-assurance-technical-security/).
- [Разбор продукта и сравнение рынка](../../../docs/products/testmu-ai.md).
