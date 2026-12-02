---
title: DeepSeek V4
slug: deepseek
category: tools
status: candidate
tags: [llm, open-weights, long-context, coding-agent, self-hosted, aipdlc]
homepage: https://api-docs.deepseek.com/
license: MIT (V4.1 Flash), Proprietary API (V4 Pro)
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Семейство LLM с 1M контекстом; self-hosted подтверждён для V4.1 Flash, V4 Pro доступен через API.
---

# DeepSeek V4

## Что это

Семейство генеративных моделей с reasoning, tool calls и контекстом 1M. На дату
проверки официальный API предлагает `deepseek-flash` на базе V4.1 Flash и
`deepseek-v4-pro`. Открытая карточка V4.1 Flash подтверждает multimodal, веса под
MIT и инструкции локального inference.

Название «DeepSeek V4» само по себе недостаточно для архитектурного решения:
варианты различаются модальностью, доступом, ресурсами и условиями использования.

## Какую проблему решает

Даёт варианты для длинных агентных задач: managed API или собственный контур с
открытыми весами V4.1 Flash. Выбор режима reasoning позволяет управлять ценой и
глубиной вычислений.

## Рекомендация whitepaper

Раздел 8.2, с. 139, включает DeepSeek V4 в open-source self-hosted модели для КИИ
при наличии GPU и MLOps. Уточнение: self-hosted и MIT подтверждены в проверенных
источниках именно для V4.1 Flash; V4 Pro в официальной документации представлен
как API-модель.

## Как используем

Пока не используем. Возможный пилот — зафиксировать точный вариант V4.1 Flash,
проверить локальный inference на целевом железе и сравнить с API Pro по одинаковым
задачам. Не обобщать результаты одного варианта на всё семейство.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение |
|---|---|---|---|
| **DeepSeek V4.1 Flash** | Self-hosted / API; MIT | 1M, multimodal, открытые веса и inference | Большая модель, требовательна к инфраструктуре |
| DeepSeek V4 Pro | Hosted API; proprietary | Reasoning и agent-настройки провайдера | Нет подтверждённого self-hosting в проверенной карточке |
| GLM-5.2 | Self-hosted / API; MIT | 1M и long-horizon coding | Значительные GPU-ресурсы |
| MiniMax M3 | Self-hosted / API; Community License | 1M, multimodal, coding | Коммерческие уведомления/авторизация по лицензии |

## Публичные референсы

- [Официальные модели, возможности и цены API](https://api-docs.deepseek.com/quick_start/pricing/).
- [Карточка V4.1 Flash, MIT и локальный inference](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash).
- [Официальное начало работы с API](https://api-docs.deepseek.com/).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; официальные inference и API-примеры указаны выше.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-deepseek.md) | Пробовать DeepSeek V4 | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [AI-Disrupt PDLC whitepaper, раздел 8.2, с. 139](https://aipdlc.ru/documents/ru/whitepaper_full_ru.pdf).
- [Релиз V4 Pro](https://api-docs.deepseek.com/news/news260813/).
