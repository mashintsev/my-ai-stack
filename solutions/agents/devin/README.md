---
title: Devin
slug: devin
category: agents
status: candidate
tags: [coding-agent, asdlc, cloud, sandbox, pull-request, browser-testing]
homepage: https://devin.ai/
license: Proprietary
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Коммерческий coding-агент Cognition с облачными сессиями, браузерными проверками и подготовкой PR.
---

# Devin

## Что это

Devin от Cognition редактирует код, запускает команды и тесты, работает
с браузером и готовит PR в облачной VM. Cognition также выпускает отдельный
локальный инструмент Devin CLI с доступом к облачным сессиям.
[Описание продукта](https://devin.ai/), [документация CLI](https://docs.devin.ai/cli/index.md).

## Какую проблему решает

Позволяет передать небольшую задачу и вернуться к ней во время ревью.
Рабочая среда агента полезна для проверки изменений, которые требуют запуска
приложения и действий в браузере.

## Как используем

Гипотеза пилота — сравнить с [Replicas](../replicas/) на однотипных правках
с воспроизводимыми проверками. Взять сценарии с CLI-тестами и с проверкой
интерфейса. Использовать синтетический репозиторий и ограничить интеграцию
этим репозиторием.

## Адаптация

См. [заметки об адаптации](adapted/README.md).

## Примеры

См. [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-devin.md) | Пробовать Devin | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений пока нет.

## Ссылки

- [Продукт и возможности облачной сессии](https://devin.ai/).
- [DeepWiki, карточка документации по репозиториям](../../asdlc/deepwiki/).
- [Указатель документации Cloud, Desktop, CLI и API](https://docs.devin.ai/llms.txt).
- [Условия платформы и обработка данных](https://cognition.com/legal/platform-terms-of-service).
- [Соглашение об обработке данных](https://cognition.com/legal/data-processing-statement).
