---
title: Hugging Face Inference Providers
slug: huggingface-inference-providers
category: frameworks
status: candidate
tags: [llm-gateway, inference, open-models, openai-compatible, managed]
homepage: https://huggingface.co/docs/inference-providers/index
license: Proprietary service; Apache-2.0 clients
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Managed inference для open models с HF token, provider selection, fallbacks и OpenAI-compatible chat API.
---

# Hugging Face Inference Providers

## Что это

Managed inference-сервис Hugging Face для text, image, video, audio, embeddings и других
задач. Один HF token открывает доступ к моделям от разных providers через native Python/JS
clients или OpenAI-compatible chat completions endpoint. Поддерживаются automatic failover
и политики `:fastest` / `:cheapest`, а также явный выбор provider.

По официальной документации routing использует OpenRouter. OpenAI-compatible endpoint
предназначен для chat completions; другие типы задач требуют native clients. Сервис managed
и proxy-based, поэтому это не локальный inference и не полное дублирование всего Hugging Face Hub.

## Какую проблему решает

Даёт единый способ вызывать open models у нескольких providers без отдельной интеграции
и биллинга для каждого. Упрощает сравнение моделей и failover при сохранении знакомого API.

## Рекомендация презентации

На с. 14 презентации Hugging Face назван, наряду с OpenRouter, шлюзом к десяткам моделей.
Для карточки выбран конкретный сервис Inference Providers, а не весь Hugging Face Hub.
Публичные model cards уже используются в каталоге отдельно как источники весов и лицензий.

## Как используем

Пока не используем. Гипотеза — одна open-weight модель через native client и OpenAI-compatible
endpoint с фиксированным provider policy. Проверить фактический provider, стоимость, ответы,
ошибки и data flow; не предполагать идентичность ответов при automatic failover.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **HF Inference Providers** | Managed; proprietary service, Apache-2.0 clients | Open models, HF ecosystem и provider policies | Внешний proxy; routing через OpenRouter; chat API ограничен |
| OpenRouter | Managed; proprietary | Широкий каталог и единый API для разных моделей | Другая учётная запись и не HF-native model workflow |
| LiteLLM | Self-hosted SDK/Gateway; MIT core + enterprise | Собственный контроль маршрутов, budgets и deployment | Требует эксплуатации и provider integrations |
| Together AI | Managed; proprietary | Hosted open models и inference platform | Другой каталог и внешняя зависимость |
| Прямой provider API | Managed/self-hosted зависит от provider | Явный data path и provider-specific возможности | Нет единого HF token и автоматического failover |

## Публичные референсы

- [Официальная документация и quickstart](https://huggingface.co/docs/inference-providers/index).
- [Цены и биллинг](https://huggingface.co/docs/inference-providers/pricing).
- [Python client `huggingface_hub`](https://github.com/huggingface/huggingface_hub).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; документация содержит text, image и embeddings сценарии.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-huggingface-inference-providers.md) | Пробовать Hugging Face Inference Providers | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Inference Providers](https://huggingface.co/docs/inference-providers/index).
- [Модели Hugging Face](https://huggingface.co/models).
