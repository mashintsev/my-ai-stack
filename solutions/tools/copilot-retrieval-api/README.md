---
title: Microsoft Copilot Retrieval API
slug: copilot-retrieval-api
category: tools
status: candidate
tags: [technology-radar, ai-stack]
homepage: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/api/ai-services/retrieval/overview
license: "Коммерческая служба; проверить условия API и подписки"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Получение релевантных фрагментов корпоративных данных Microsoft 365 с учётом прав пользователя.
---

# Microsoft Copilot Retrieval API

## Что это

Получение релевантных фрагментов корпоративных данных Microsoft 365 с учётом прав пользователя. Назначение сверено с официальным источником; условия всех коммерческих редакций и использования SDK требуют отдельной проверки.

## Какую проблему решает

Задача: сравнение штатного retrieval с собственным индексом. Без специализированного подхода остаётся вариант: самостоятельный RAG.

## Как используем

Гипотеза пилота: сравнение штатного retrieval с собственным индексом. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-copilot-retrieval-api.md) | Пробовать Microsoft Copilot Retrieval API | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Microsoft Copilot Retrieval API — первоисточник](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/api/ai-services/retrieval/overview).
- [Thoughtworks Technology Radar, Vol. 35, позиция 51 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
