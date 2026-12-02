---
title: DeepWiki
slug: deepwiki
category: asdlc
status: candidate
tags: [codebase, documentation, wiki, mcp, hosted]
homepage: https://deepwiki.com/
license: Proprietary hosted service
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Облачная вики Cognition по GitHub-репозиториям с диаграммами, вопросами к коду и MCP.
---

# DeepWiki

## Что это

DeepWiki от Cognition строит интерактивную документацию и диаграммы по
GitHub-репозиториям. Веб-интерфейс позволяет изучать разделы и задавать вопросы
по коду. Публичный DeepWiki MCP даёт клиенту оглавление, содержимое страниц
и ответы на вопросы. Для приватных репозиториев документация указывает Devin
с учётной записью и аутентифицированным Devin MCP.
[Обзор DeepWiki](https://cognition.com/blog/deepwiki),
[документация MCP](https://docs.devin.ai/work-with-devin/deepwiki-mcp).

## Какую проблему решает

Помогает быстро разобраться в незнакомой публичной библиотеке: найти связанный
с вопросом модуль и перейти к исходникам для проверки ответа.

## Как используем

Гипотеза пилота — взять один публичный репозиторий с доступной в сервисе вики
и проверить ответы через веб-интерфейс и MCP. Для каждого вопроса заранее
зафиксировать версию кода и контрольные исходники. Проверку приватной
индексации рассматривать отдельно в контексте [Devin](../../agents/devin/).

## Альтернативы

| Решение | Где выполняется | Результат |
|---|---|---|
| **DeepWiki** | Сервис Cognition | Веб-вики и Q&A, доступ через MCP |
| [DeepWiki-Open](../deepwiki-open/) | На инфраструктуре команды | Веб-вики и Q&A с выбранным модельным провайдером |
| [OpenWiki](../openwiki/) | CLI или подключённый coding-агент | Markdown-вики в репозитории с указателями на исходники |

## Адаптация

См. [заметки об адаптации](adapted/README.md).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-deepwiki.md) | Пробовать DeepWiki | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Публичная веб-вики](https://deepwiki.com/).
- [Анонс Cognition](https://cognition.com/blog/deepwiki).
- [Инструменты и протоколы DeepWiki MCP](https://docs.devin.ai/work-with-devin/deepwiki-mcp).
