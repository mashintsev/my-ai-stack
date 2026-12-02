---
title: Qwen 4
slug: qwen
category: tools
status: candidate
tags: [llm, multimodal, long-context, coding-agent, api, aipdlc]
homepage: https://qwen.ai/blog?id=qwen4-max
license: Proprietary (Qwen4-Max)
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Мультимодальная Qwen4-Max с 1M контекстом через API; self-hosted веса не подтверждены.
---

# Qwen 4

## Что это

Поколение моделей Qwen, представленное на дату проверки флагманом Qwen4-Max.
Официальная интеграция подтверждает текст, изображения и видео, reasoning-режимы
и использование в Qwen Code через Model Studio, QwenCloud и подписку. Публичные
веса Qwen4-Max в официальных материалах не предоставлены.

## Какую проблему решает

Hosted модель для мультимодальных и длинных coding/agent задач без собственного
inference-кластера. Это другой эксплуатационный профиль, чем self-hosted open-weight
модели.

## Рекомендация whitepaper

Раздел 8.2, с. 139, включает Qwen 4 в open-source self-hosted варианты для КИИ.

**Расхождение при проверке:** Qwen4-Max официально доступен как hosted модель, но
подтверждения публичных весов и self-hosted лицензии не найдено. Поэтому сценарий
whitepaper для этой версии не подтверждён; нельзя автоматически переносить условия
предыдущих open-weight поколений Qwen.

## Как используем

Пока не используем. Для hosted API возможен отдельный пилот мультимодальных задач.
Для КИИ/self-hosted выбрать модель с фактически опубликованными весами и подходящей
лицензией, повторно проверив Qwen при смене условий.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение |
|---|---|---|---|
| **Qwen4-Max** | Hosted API; proprietary | Текст/изображение/видео, reasoning, Qwen Code | Self-hosted веса и лицензия не подтверждены |
| GLM-5.2 | Self-hosted / API; MIT | Открытые веса и 1M контекст | Требует значительных GPU-ресурсов |
| DeepSeek V4.1 Flash | Self-hosted / API; MIT | Мультимодальность и открытый inference | Требует развёртывания большой модели |
| MiniMax M3 | Self-hosted / API; Community License | Мультимодальность, 1M, coding | Коммерческие условия Community License |

## Публичные референсы

- [Официальная интеграция Qwen4-Max в Qwen Code](https://qwenlm.github.io/qwen-code-docs/en/blog/updates/weekly-update-2026-11-19/).
- [Официальный блог Qwen](https://qwen.ai/blog?id=qwen4-max).
- [Quickstart Qwen Code](https://qwenlm.github.io/qwen-code-docs/en/users/quickstart/).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; официальные сценарии Qwen Code указаны выше.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-qwen.md) | Пробовать Qwen 4 | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [AI-Disrupt PDLC whitepaper, раздел 8.2, с. 139](https://aipdlc.ru/documents/ru/whitepaper_full_ru.pdf).
- [Qwen репозитории](https://github.com/QwenLM).
