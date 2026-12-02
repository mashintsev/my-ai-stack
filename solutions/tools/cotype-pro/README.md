---
title: Cotype Pro 2
slug: cotype-pro
category: tools
status: candidate
tags: [llm, russian-language, on-prem, enterprise, rag, aipdlc]
homepage: https://mts.ai/tehnologii/mts-ai-vypustila-cotype-pro-2-vtoroe-pokolenie-llm-dlya-biznesa/
license: Proprietary
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Корпоративная русскоязычная LLM с on-prem поставкой, 128K контекстом и RAG-сценариями.
---

# Cotype Pro 2

## Что это

Проприетарная LLM для корпоративных сценариев. Вендор заявляет контекст до 128K,
поддержку tool calling и RAG, а также развёртывание на инфраструктуре заказчика без
внешних серверов. Это не open-weight модель.

## Какую проблему решает

Даёт русскоязычную генеративную модель для внутреннего контура, где hosted API
неприемлем, но организация готова приобрести и эксплуатировать коммерческое решение.

## Рекомендация whitepaper

Раздел 8.2, с. 139, относит Cotype Pro 2 к приоритетным отечественным коммерческим
моделям для ПДн, регуляторного и финансового контекста. Возможность on-prem
подтверждается публикацией вендора, но конкретное соответствие требованиям всё
равно определяется договором и архитектурой внедрения.

## Как используем

Пока не используем. Возможный пилот — RAG по обобщённым документам и tool calling
в закрытом контуре. До него проверить аппаратные требования, условия лицензии,
поддержку текущей версии и необходимость перехода на более новую.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение |
|---|---|---|---|
| **Cotype Pro 2** | On-prem; proprietary | Корпоративная поставка, 128K по данным вендора | Стоимость, закрытость, собственная эксплуатация |
| T-Pro 2.0 | Self-hosted; Apache-2.0 | Открытые веса и русская адаптация | Меньше готовой корпоративной поддержки |
| YandexGPT 5.1 Pro | Hosted API; proprietary | Managed API и явная версия | Нет on-prem, контекст 32K |
| GigaChat 3 Ultra | Hosted API; proprietary | Parallel function calling | На дату проверки нет доступа юрлиц к Ultra |

## Публичные референсы

- [Официальный релиз с характеристиками и примерами применения](https://mts.ai/tehnologii/mts-ai-vypustila-cotype-pro-2-vtoroe-pokolenie-llm-dlya-biznesa/).
- [Руководство администратора и установка](https://mts.ai/product/generative-ai-solutions/cotype-doc-admin/).
- [Пример корпоративных помощников на базе модели](https://mts.ai/resheniya/mts-ai-vypustila-korporativnyh-ii-pomoshhnikov-dlya-poiska-po-dokumentam-i-analitiki/).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет. Публикация вендора описывает сортировку обращений и
создание описаний событий; это внешние заявления, не наши результаты.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-cotype-pro.md) | Пробовать Cotype Pro 2 | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [AI-Disrupt PDLC whitepaper, раздел 8.2, с. 139](https://aipdlc.ru/documents/ru/whitepaper_full_ru.pdf).
- [Cotype документация](https://mts.ai/product/generative-ai-solutions/cotype-doc-admin/).
