---
id: ADR-graphiti-0001
title: Пробовать Graphiti
status: proposed
date: 2026-11-25
supersedes:
superseded_by:
---

# ADR-graphiti-0001: Пробовать Graphiti

## Контекст

Для меняющихся требований и решений важны временная действительность и происхождение
фактов. Обычный vector search не даёт готовой temporal model, а самостоятельный графовый
слой требует значительной разработки.

## Рассмотренные варианты

1. **Graphiti** — temporal graph и provenance; требует backend и production-обвязки.
2. **Mem0 / Zep** — более простой memory API либо готовая коммерческая платформа.
3. **Ничего не менять** — хранить текущие документы и связи без temporal memory.

## Решение

Предлагается пилот `graphiti-core` в собственном сервисе с Neo4j и синтетическими episodes.
Reference MCP/REST servers не использовать как production из-за явного отсутствия защиты.

## Критерии успеха

- `task_success_rate` — выше document-search baseline на временных и provenance-запросах.
- `cost_per_task` и `tokens_per_task` — включают построение и обновление графа.
- `agent_time_per_task` — измерено отдельно для ingestion и retrieval.
- Каждый производный факт в тестовом наборе прослеживается до episode; tenant checks пройдены.

## Последствия

- Плюсы: временная модель, provenance, открытая библиотека и выбор graph backend.
- Минусы / риски: сложность extraction, стоимость LLM, graph operations и безопасность.
- Что нужно сделать: реализовать auth, isolation, retention и контроль structured output.

## Пересмотр

После пилота, при смене поддерживаемых backends или появлении production-ready server.
