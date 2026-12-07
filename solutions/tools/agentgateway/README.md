---
title: agentgateway
slug: agentgateway
category: tools
status: candidate
tags: [technology-radar, ai-stack]
homepage: https://github.com/agentgateway/agentgateway
license: "Apache-2.0"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Шлюз для модельного и агентного трафика.
---

# agentgateway

## Что это

Шлюз для модельного и агентного трафика. Назначение сверено с публичным репозиторием; лицензия указана по его метаданным, не является оценкой условий всех редакций.

## Какую проблему решает

Задача: центральный доступ к моделям и MCP. Без специализированного подхода остаётся вариант: LiteLLM.

## Как используем

Гипотеза пилота: центральный доступ к моделям и MCP. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-agentgateway.md) | Пробовать agentgateway | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [agentgateway — первоисточник](https://github.com/agentgateway/agentgateway).
- [Thoughtworks Technology Radar, Vol. 35, позиция 59 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
