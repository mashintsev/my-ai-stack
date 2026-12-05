---
title: Cloudflare Code Mode
slug: cloudflare-codemode
category: frameworks
status: candidate
tags: [mcp, tool-use, typescript, sandbox]
homepage: https://developers.cloudflare.com/agents/tools/codemode/how-it-works/
license: MIT
version_tested:
added: 2026-12-04
review_by: 2027-03-04
summary: Пакет для композиции инструментов агентом через JavaScript с типизированным описанием API.
---

# Cloudflare Code Mode

## Что это

Пакет `@cloudflare/codemode` даёт модели описания методов на TypeScript и исполняет сгенерированный JavaScript с разрешёнными коннекторами. Текущая документация описывает поиск методов, запрос их типов и отдельный runtime для истории, согласований и повторного исполнения. API экспериментальный. MIT относится к пакету.

## Какую проблему решает

Позволяет объединять зависимые обращения к инструментам и возвращать модели компактный результат.

## Как используем

Гипотеза пилота — читать и агрегировать синтетические данные через тестовые интерфейсы. Проверить результат, обработку ошибок, доступные возможности среды и расход. Собственных прогонов пока нет.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-cloudflare-codemode.md) | Пробовать Cloudflare Code Mode | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Документация Cloudflare](https://developers.cloudflare.com/agents/tools/codemode/how-it-works/).
- [Разбор источника](../../../docs/sources/cloudflare-code-mode.md).
- [Пакет и лицензия MIT](https://github.com/cloudflare/agents/blob/main/packages/codemode/package.json).
