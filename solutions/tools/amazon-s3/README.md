---
title: Amazon S3
slug: amazon-s3
category: tools
status: candidate
tags: [object-storage, audit, worm, object-lock, idp, aipdlc]
homepage: https://aws.amazon.com/s3/
license: Proprietary
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Объектное хранилище с Object Lock для неизменяемого архива журналов агентных сессий.
---

# Amazon S3

## Что это

Управляемое объектное хранилище AWS. Для контура аудита важен S3 Object Lock:
WORM-хранение версий объектов с retention period или legal hold, включая режимы
Governance и Compliance.

## Какую проблему решает

Журнал агентных действий теряет доказательную ценность, если его можно незаметно
переписать или удалить. Object Lock ограничивает изменение и удаление версий на
заданный срок.

## Рекомендация whitepaper

Раздел 4.1, с. 72, предлагает ежедневную ротацию JSONL-журнала и архивацию в S3
с блокировкой объектов. Это не требование именно к AWS: при локализации нужен
S3-совместимый сервис с эквивалентной семантикой неизменяемости.

## Как используем

Пока не используем. Возможный сценарий — отдельный bucket с Versioning и Object
Lock, сначала Governance для проверки процесса, затем Compliance после юридической
и операционной оценки сроков хранения.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение |
|---|---|---|---|
| **Amazon S3** | Managed AWS; проприетарный сервис | Зрелый Object Lock и масштабирование | Cloud lock-in, передача данных и стоимость |
| MinIO | Self-hosted / managed; AGPLv3 и commercial | S3-совместимый API в собственном контуре | Нужно проверять эквивалентность функций и эксплуатировать HA |
| Ceph RGW | Self-hosted; LGPL-2.1/3.0 | Универсальное распределённое хранилище | Сложная эксплуатация и тестирование S3-семантики |
| Azure Blob immutable storage | Managed Azure; проприетарный сервис | Политики неизменяемости в экосистеме Azure | Другой API и cloud lock-in |

## Публичные референсы

- [Официальное описание Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html).
- [Настройка Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock-configure.html).
- [Общее руководство S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/GetStartedWithS3.html).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; публичные руководства указаны выше.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-amazon-s3.md) | Пробовать Amazon S3 | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [AI-Disrupt PDLC whitepaper, раздел 4.1, с. 72](https://aipdlc.ru/documents/ru/whitepaper_full_ru.pdf).
- [Руководство пользователя S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html).
