---
title: Cloudflare Dynamic Workers
slug: cloudflare-dynamic-workers
category: tools
status: candidate
tags: [sandbox, javascript, v8, runtime]
homepage: https://developers.cloudflare.com/dynamic-workers/
license: Коммерческий сервис Cloudflare Workers
version_tested:
added: 2026-12-04
review_by: 2027-03-04
summary: Среда Cloudflare для динамического запуска JavaScript в изолятах V8 с управляемыми привязками.
---

# Cloudflare Dynamic Workers

## Что это

Dynamic Workers загружает код во время исполнения через Worker Loader. Родительский Worker задаёт окружение, включая привязки и правила исходящих соединений. Code Mode использует этот механизм для выполнения JavaScript агента. Размещённое исполнение доступно на Workers Paid. Расход зависит от числа созданных Workers, запросов и времени CPU.

## Какую проблему решает

Даёт приложению возможность запускать новый код по запросу и задавать доступные ему возможности из родительского Worker.

## Как используем

Гипотеза пилота — читать и агрегировать синтетические данные через тестовые интерфейсы. Проверить результат, обработку ошибок, доступные возможности среды и расход. Собственных прогонов пока нет.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-cloudflare-dynamic-workers.md) | Пробовать Cloudflare Dynamic Workers | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Документация Cloudflare](https://developers.cloudflare.com/dynamic-workers/).
- [Разбор источника](../../../docs/sources/cloudflare-code-mode.md).
- [Тарифы Dynamic Workers](https://developers.cloudflare.com/dynamic-workers/pricing/).
