---
title: MiniMax M3
slug: minimax
category: tools
status: candidate
tags: [llm, open-weights, multimodal, long-context, coding-agent, aipdlc]
homepage: https://www.minimax.io/models/text/m3
license: MiniMax Community License
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Мультимодальная open-weight LLM с 1M контекстом и self-hosted inference, но community-лицензией.
---

# MiniMax M3

## Что это

Мультимодальная LLM для текста, изображений и видео, coding и agentic workflows.
Официальная карточка подтверждает 1M контекст, публичные веса и запуск через
SGLang, vLLM, Transformers и другие frameworks. Доступен hosted API.

Веса используют MiniMax Community License, а не MIT/Apache: предусмотрены
обозначение продукта, уведомление о коммерческом использовании, а при превышении
указанного порога выручки — предварительное письменное разрешение.

## Какую проблему решает

Позволяет исследовать длинные мультимодальные агентные задачи hosted или в
собственном контуре, если условия community-лицензии приемлемы.

## Рекомендация whitepaper

Раздел 8.2, с. 139, включает MiniMax M3 в open-source self-hosted модели для КИИ.
Self-hosting подтверждён, но слово open-source требует оговорки: лицензия содержит
дополнительные коммерческие и use restrictions и не должна считаться безусловно
свободной.

## Как используем

Пока не используем. До технического пилота провести лицензионную проверку. Затем
оценить локальный inference, мультимодальные и coding-задачи на одинаковом наборе
с MIT-альтернативами.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение |
|---|---|---|---|
| **MiniMax M3** | Self-hosted / API; Community License | 1M, native multimodal, открытые веса | Уведомление/авторизация и запрещённые применения |
| GLM-5.2 | Self-hosted / API; MIT | 1M, permissive license, long-horizon coding | Значительные ресурсы |
| DeepSeek V4.1 Flash | Self-hosted / API; MIT | 1M, multimodal, MIT | Большая инфраструктура inference |
| Qwen4-Max | Hosted API; proprietary | Мультимодальность и интеграция с Qwen Code | Нет подтверждённых публичных весов |

## Публичные референсы

- [Официальная модельная карточка и локальный запуск](https://huggingface.co/MiniMaxAI/MiniMax-M3).
- [Полный текст Community License](https://huggingface.co/MiniMaxAI/MiniMax-M3/blob/main/LICENSE).
- [Официальный API и примеры](https://platform.minimax.io/docs/api-reference/api-overview).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; официальные deployment-инструкции указаны выше.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-minimax.md) | Пробовать MiniMax M3 | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [AI-Disrupt PDLC whitepaper, раздел 8.2, с. 139](https://aipdlc.ru/documents/ru/whitepaper_full_ru.pdf).
- [Официальное описание M3](https://www.minimax.io/blog/minimax-m3).
