---
title: GigaChat 3 Ultra
slug: gigachat
category: tools
status: candidate
tags: [llm, russian-language, api, tool-calling, aipdlc]
homepage: https://developers.sber.ru/docs/ru/gigachat/models/gigachat-3-ultra
license: Proprietary
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Русскоязычная LLM с API и parallel function calling; доступность для бизнеса ограничена.
---

# GigaChat 3 Ultra

## Что это

Проприетарная генеративная модель семейства GigaChat с API `GigaChat-3-Ultra`.
Официальная документация подтверждает chat completions и параллельную работу с
функциями. Это hosted-доступ, а не публичные веса для self-hosting.

## Какую проблему решает

Потенциально закрывает русскоязычные генеративные и агентные сценарии через API
с function calling. Для корпоративного контура ключевыми являются условия доступа,
обработки данных и эксплуатационные гарантии, а не только качество модели.

## Рекомендация whitepaper

Раздел 8.2, с. 139, относит GigaChat 3 Ultra к отечественным коммерческим моделям
и назначает приоритет для задач с ПДн, регуляторным контекстом и финансовыми
данными.

**Расхождение при проверке:** официальная страница модели указывает доступ только
физическим лицам во Freemium; физические и юридические лица на платных тарифах
доступа не имеют. Поэтому подтвердить применимость именно этой версии для
корпоративного сценария whitepaper нельзя. Локализация данных сама по себе также
не заменяет юридическую проверку.

## Как используем

Пока не используем. Для организации сначала проверить договорную доступность и
условия обработки данных. Если они не подтверждены, сравнивать другие доступные
модели семейства или self-hosted альтернативы, а не строить production вокруг
ограничения Freemium.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение |
|---|---|---|---|
| **GigaChat 3 Ultra** | Hosted API; proprietary | Русский язык, parallel function calling | На дату проверки нет платного доступа юрлиц к Ultra |
| YandexGPT 5.1 Pro | Hosted API; proprietary | Явный model URI и OpenAI-совместимый API | Только hosted, контекст 32K |
| Cotype Pro 2 | On-prem / commercial | Корпоративная поставка в собственный контур | Проприетарная лицензия и procurement |
| T-Pro 2.0 | Self-hosted / hosted; Apache-2.0 | Открытые веса и русская гибридная reasoning-модель | Нужны собственные GPU, evals и эксплуатация |

## Публичные референсы

- [Официальная страница модели и ограничение доступа](https://developers.sber.ru/docs/ru/gigachat/models/gigachat-3-ultra).
- [Пример вызова chat completions](https://developers.sber.ru/docs/ru/gigachat/api/reference/rest/post-chat).
- [Выбор модели](https://developers.sber.ru/docs/ru/gigachat/guides/selecting-a-model).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; официальные API-примеры указаны выше.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-gigachat.md) | Пробовать GigaChat 3 Ultra | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [AI-Disrupt PDLC whitepaper, раздел 8.2, с. 139](https://aipdlc.ru/documents/ru/whitepaper_full_ru.pdf).
- [История моделей GigaChat](https://developers.sber.ru/docs/ru/gigachat/models/updates).
