---
title: Agent Client Protocol (ACP)
slug: agent-client-protocol
category: frameworks
status: candidate
tags: [technology-radar, ai-stack]
homepage: https://github.com/agentclientprotocol/agent-client-protocol
license: "Apache-2.0"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Протокол взаимодействия клиентских приложений и coding-агентов.
---

# Agent Client Protocol (ACP)

## Что это

Протокол взаимодействия клиентских приложений и coding-агентов. Назначение сверено с публичным репозиторием; лицензия указана по его метаданным, не является оценкой условий всех редакций.

## Какую проблему решает

Задача: интеграция редакторов с агентными runtime. Без специализированного подхода остаётся вариант: индивидуальные SDK.

## Как используем

Гипотеза пилота: интеграция редакторов с агентными runtime. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-agent-client-protocol.md) | Пробовать Agent Client Protocol (ACP) | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Agent Client Protocol (ACP) — первоисточник](https://github.com/agentclientprotocol/agent-client-protocol).
- [Thoughtworks Technology Radar, Vol. 35, позиция 57 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
