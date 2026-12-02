---
id: ADR-huggingface-inference-providers-0001
title: Пробовать Hugging Face Inference Providers
status: proposed
date: 2026-11-25
supersedes:
superseded_by:
---

# ADR-huggingface-inference-providers-0001: Пробовать Hugging Face Inference Providers

## Контекст

Для open models нужны единый API и предсказуемый provider selection без отдельных интеграций.
HF Inference Providers даёт такой managed слой, но использует proxy и routing через OpenRouter,
поэтому требует отдельной оценки data path и фактического provider.

## Рассмотренные варианты

1. **HF Inference Providers** — HF-native доступ и policies; managed external proxy.
2. **OpenRouter / LiteLLM** — более широкий gateway либо собственный контур.
3. **Ничего не менять** — прямые provider APIs и собственный fallback.

## Решение

Предлагается пилот одной open-weight модели через native client и OpenAI-compatible endpoint
с явным provider, затем отдельная проверка automatic policy на допустимых данных.

## Критерии успеха

- `task_success_rate` — не ниже прямого provider baseline для той же модели.
- `cost_per_task` — сопоставлено с provider pricing без скрытых judge/routing затрат.
- `agent_time_per_task` — измерены latency и failover.
- Каждый прогон фиксирует фактический provider; все data-flow и failover acceptance-тесты пройдены.

## Последствия

- Плюсы: HF token, open models, native clients и provider policies.
- Минусы / риски: proxy dependency, routing через OpenRouter и различия provider responses.
- Что нужно сделать: зафиксировать модель, provider и требования к региону/данным.

## Пересмотр

После пилота или при изменении routing, доступных providers и цен.
