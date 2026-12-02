---
id: ADR-openrouter-0001
title: Пробовать OpenRouter
status: proposed
date: 2026-11-25
supersedes:
superseded_by:
---

# ADR-openrouter-0001: Пробовать OpenRouter

## Контекст

Прямые provider integrations усложняют сравнение моделей и fallback. OpenRouter ускоряет доступ
к каталогу, но добавляет внешнего посредника и меняет data path, поэтому не является универсальной
заменой self-hosted LiteLLM.

## Рассмотренные варианты

1. **OpenRouter** — быстрый managed gateway; внешняя обработка и provider variance.
2. **LiteLLM / HF Inference Providers** — собственный gateway либо HF-managed routing.
3. **Ничего не менять** — прямые API отдельных providers.

## Решение

Предлагается пилот на синтетическом eval set с фиксированными маршрутами и без автоматического
fallback в чувствительных задачах. Стоимость и фактический provider журналировать.

## Критерии успеха

- `task_success_rate` — не ниже прямых provider calls на одном наборе задач.
- `cost_per_task` и `tokens_per_task` — сопоставимы с прямыми вызовами и учитывают routing.
- `agent_time_per_task` — задержка и fallback измерены отдельно.
- Все ответы содержат ожидаемый model/provider идентификатор; data policy проверена.

## Последствия

- Плюсы: единый API, каталог, fallbacks и меньше интеграционной работы.
- Минусы / риски: внешняя обработка, лимиты, provider variance и дополнительный посредник.
- Что нужно сделать: определить разрешённые маршруты, retention и failure policy.

## Пересмотр

После пилота или при изменении маршрутизации, data policy и условий provider.
