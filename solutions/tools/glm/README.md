---
title: GLM-5.2
slug: glm
category: tools
status: candidate
tags: [llm, open-weights, mit, long-context, coding-agent, aipdlc]
homepage: https://huggingface.co/zai-org/GLM-5.2
license: MIT
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Открытая MIT-модель для long-horizon задач с 1M контекстом и self-hosted inference.
---

# GLM-5.2

## Что это

Open-weight модель Z.ai для long-horizon задач, coding и agents. Официальная
карточка подтверждает 1M-контекст, MIT-лицензию и локальный запуск через SGLang,
vLLM, Transformers, KTransformers и другие frameworks. Доступна и через hosted API.

## Какую проблему решает

Позволяет развернуть модель для длинных агентных задач в собственном контуре без
обязательной передачи данных провайдеру и без регионального ограничения в тексте
лицензии.

## Рекомендация whitepaper

Раздел 8.2, с. 139, включает GLM-5.2 в open-source self-hosted модели, оптимальные
для КИИ при наличии GPU-кластера и MLOps-экспертизы. Техническая возможность
self-hosting подтверждается; пригодность конкретной инфраструктуры для КИИ требует
отдельной оценки.

## Как используем

Пока не используем. Возможный пилот — ограниченный набор длинных coding-задач,
оценка качества, памяти, пропускной способности и стоимости GPU. Не переносить
бенчмарки вендора в ожидаемый production-результат.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение |
|---|---|---|---|
| **GLM-5.2** | Self-hosted / API; MIT | Открытые веса, 1M контекст, long-horizon coding | Очень большие ресурсные требования |
| DeepSeek V4.1 Flash | Self-hosted / API; MIT для V4.1 Flash | 1M, multimodal, открытая карточка inference | Варианты V4 различаются лицензией и доступностью |
| MiniMax M3 | Self-hosted / API; MiniMax Community License | 1M, multimodal, coding и agents | Уведомление/авторизация для коммерческого использования |
| Qwen4-Max | Hosted API; proprietary | 1M и мультимодальные агентные сценарии | Публичные веса на дату проверки не выпущены |

## Публичные референсы

- [Официальная модельная карточка, лицензия и deployment](https://huggingface.co/zai-org/GLM-5.2).
- [Официальный блог Z.ai](https://z.ai/blog/glm-5.2).
- [Примеры локального запуска](https://huggingface.co/zai-org/GLM-5.2#serve-glm-52-locally).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; публичные deployment-инструкции указаны выше.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-glm.md) | Пробовать GLM-5.2 | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [AI-Disrupt PDLC whitepaper, раздел 8.2, с. 139](https://aipdlc.ru/documents/ru/whitepaper_full_ru.pdf).
- [Технический отчёт](https://arxiv.org/abs/2602.15763).

Внешний контекст: [Thoughtworks Technology Radar, Vol. 35](../../../docs/sources/thoughtworks-technology-radar-vol-35.md) — GLM (Assess, № 93). Рекомендации автора не меняют наш статус или результаты.
