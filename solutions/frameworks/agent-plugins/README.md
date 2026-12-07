---
title: Agent Plugins
slug: agent-plugins
category: frameworks
status: candidate
tags: [technology-radar, ai-stack]
homepage: https://github.com/agentplugins/agent-plugins-spec
license: "SPDX не определён; проверить лицензию спецификации"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Открытая спецификация упаковки расширений агентов.
---

# Agent Plugins

## Что это

Открытая спецификация упаковки расширений агентов. Назначение сверено с официальным источником; условия всех коммерческих редакций и использования SDK требуют отдельной проверки.

## Какую проблему решает

Задача: проверка переносимости набора навыков между совместимыми клиентами. Без специализированного подхода остаётся вариант: форматы отдельных поставщиков.

## Как используем

Гипотеза пилота: проверка переносимости набора навыков между совместимыми клиентами. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-agent-plugins.md) | Пробовать Agent Plugins | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Agent Plugins — первоисточник](https://github.com/agentplugins/agent-plugins-spec).
- [Thoughtworks Technology Radar, Vol. 35, позиция 58 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
