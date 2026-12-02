---
title: n8n
slug: n8n
category: orchestration
status: candidate
tags: [workflow-automation, integrations, business-processes, self-hosted, fair-code]
homepage: https://n8n.io/
license: Sustainable Use License; n8n Enterprise License
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Fair-code платформа визальных workflows и интеграций с self-hosted Community и коммерческими редакциями.
---

# n8n

## Что это

Fair-code платформа workflow automation с визальным canvas, custom code, AI agents и
большой библиотекой интеграций. Поддерживает cloud и self-hosted deployment. Community,
Business и Enterprise editions различаются возможностями и лицензионными условиями.

n8n распространяется под Sustainable Use License и n8n Enterprise License: исходный код
доступен, но это не обычный permissive open source. Назначение использования и ограничения
лицензии нужно проверить до внедрения, особенно при предоставлении сервиса другим командам.

## Какую проблему решает

Связывает бизнес-приложения и повторяемые процессы без отдельного кода для каждой интеграции.
Даёт визальные ветвления, human approvals и наблюдаемость выполнения, сохраняя возможность
добавлять собственные узлы и код.

## Рекомендация презентации

На с. 9 презентации n8n назван движком бизнес-процессов, на с. 11–12 — `workflow engine`
среди общих platform services. Это не доказывает durable execution или agent checkpointing:
такие свойства следует оценивать по официальной документации и пилоту отдельно.

## Как используем

Пока не используем. Гипотеза — процесс «событие → обогащение → ручное подтверждение →
действие» с двумя интеграциями и контролем повторного запуска. Проверить лицензию Community,
retry/recovery, credentials, очередь и экспорт workflow перед сравнением с Temporal.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **n8n** | Cloud/self-hosted; SUL/Enterprise | Визальные интеграции, custom code и быстрый процесс | Fair-code ограничения; durable semantics проверять отдельно |
| Node-RED | Self-hosted; Apache-2.0 | Зрелый flow-based runtime и IoT/integration ecosystem | Меньше enterprise collaboration и AI-функций из коробки |
| Windmill | Cloud/self-hosted; open-source core + enterprise | Code-first workflows, scripts и internal apps | Сложнее для нетехнического пользователя; редакции различаются |
| Temporal | Self-hosted/Cloud; MIT server | Доказанный durable execution и recovery | Требует программирования и не даёт визуального no-code canvas |
| Apache Airflow | Self-hosted/managed; Apache-2.0 | Зрелые расписания и data pipelines | Не основной инструмент interactive business integrations |

## Публичные референсы

- [Self-hosted deployment и редакции](https://docs.n8n.io/hosting/).
- [Репозиторий, quickstart и лицензии](https://github.com/n8n-io/n8n).
- [Публичная библиотека workflow-шаблонов](https://n8n.io/workflows/).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; публичные templates указаны выше и не являются нашими результатами.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-n8n.md) | Пробовать n8n | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Документация n8n](https://docs.n8n.io/).
- [Условия лицензирования](https://github.com/n8n-io/n8n#license).
