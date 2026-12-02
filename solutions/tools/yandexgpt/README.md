---
title: YandexGPT 5.1 Pro
slug: yandexgpt
category: tools
status: candidate
tags: [llm, russian-language, api, openai-compatible, aipdlc]
homepage: https://yandex.cloud/ru/docs/ai-studio/concepts/generation/models
license: Proprietary
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Hosted LLM с явным model URI, 32K контекстом и OpenAI-совместимым API.
---

# YandexGPT 5.1 Pro

## Что это

Проприетарная генеративная модель в Yandex AI Studio. Точный URI —
`gpt://<идентификатор_каталога>/yandexgpt-5.1`; документация указывает контекст
32K и доступ через генеративный и OpenAI-совместимый API. Self-hosted веса этой
версии не публикуются.

## Какую проблему решает

Даёт управляемый API для русскоязычных и общих генеративных задач без собственного
inference-кластера. Явный URI уменьшает риск незапланированного перехода между
версиями.

## Рекомендация whitepaper

Раздел 8.2, с. 139, включает YandexGPT 5.1 Pro в приоритетные отечественные
коммерческие модели для ПДн, регуляторного и финансового контекста. Whitepaper не
приводит договорных или юридических доказательств соответствия; их нужно проверять
отдельно.

## Как используем

Пока не используем. Возможный пилот — явный URI, отключённое логирование
чувствительных запросов, сравнение с self-hosted моделью по качеству, стоимости и
задержке. Не использовать устаревающие alias вместо фиксированного URI.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение |
|---|---|---|---|
| **YandexGPT 5.1 Pro** | Hosted API; proprietary | Managed API, явная версия, 32K контекст | Нет self-hosting, жизненный цикл версии |
| GigaChat 3 Ultra | Hosted API; proprietary | Parallel function calling | На дату проверки нет доступа юрлиц к Ultra |
| Cotype Pro 2 | On-prem / commercial | Длинный контекст и развёртывание в периметре | Коммерческая поставка и эксплуатация |
| T-Pro 2.0 | Self-hosted; Apache-2.0 | Открытые веса и русская адаптация | Требует GPU и собственного контроля качества |

## Публичные референсы

- [Официальный каталог моделей, URI и контекст](https://yandex.cloud/ru/docs/ai-studio/concepts/generation/models).
- [Примеры использования API](https://yandex.cloud/ru/docs/ai-studio/concepts/generation/models#examples).
- [Жизненный цикл моделей](https://yandex.cloud/ru/docs/ai-studio/concepts/generation/models#lifecycle).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; официальные API-примеры указаны выше.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-yandexgpt.md) | Пробовать YandexGPT 5.1 Pro | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [AI-Disrupt PDLC whitepaper, раздел 8.2, с. 139](https://aipdlc.ru/documents/ru/whitepaper_full_ru.pdf).
- [Yandex AI Studio документация](https://yandex.cloud/ru/docs/ai-studio/).
