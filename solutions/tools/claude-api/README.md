---
title: Claude API
slug: claude-api
category: tools
status: candidate
tags: [llm, anthropic, messages-api, tool-calling, coding-agent, managed]
homepage: https://platform.claude.com/docs/en/home
license: Proprietary service
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Managed API семейства Claude с прямым Messages access, tool calling и вариантами для coding и reasoning.
---

# Claude API

## Что это

Managed developer platform Anthropic для доступа к моделям Claude. Messages API даёт прямой
model access: приложение формирует turns, хранит conversation state и реализует собственный
tool loop. Managed Agents являются отдельной managed infrastructure и не смешиваются в этой
карточке с базовым Messages API.

Модельное семейство покрывает разные сценарии стоимости, скорости и сложности, включая
long-horizon agents и coding. Конкретную модель, региональную доступность, лимиты и условия
использования нужно фиксировать до пилота; публичный API не означает self-hosted веса.

## Какую проблему решает

Позволяет встроить Claude в собственное приложение без готового Claude Code runtime.
Подходит там, где нужны собственные состояние, инструменты и workflow, но managed model
inference допустим политикой данных.

## Рекомендация презентации

Claude назван на с. 3 среди сменных моделей, а на с. 14 Anthropic указан как прямой provider
в реестре. Это отдельная роль от основного runtime Claude Code на с. 13: карточка описывает
именно model API, а не coding-agent и не Agent SDK.

## Как используем

Пока не используем. Гипотеза — Messages API с собственным tool loop и детерминированным
eval set для сравнения с Kimi и GLM. Зафиксировать model ID, regional availability, стоимость,
ошибки и data handling; не измерять одновременно эффект смены harness.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **Claude API** | Managed/cloud platforms; proprietary | Зрелые coding/reasoning модели и Messages API | Внешний inference, региональные и тарифные ограничения |
| OpenAI API | Managed; proprietary | Широкая модельная экосистема и Responses/tooling | Другой API и provider lock-in |
| Kimi | Hosted API и отдельные open weights | K3.1 Pro 1M и OpenAI/Anthropic-compatible форматы | Доступность и self-host зависят от версии |
| GLM | Hosted и отдельные open weights | Длинный контекст и self-hosted варианты | Требуется сравнение конкретных версий и tooling |
| OpenRouter / LiteLLM | Managed либо self-hosted gateway | Единый доступ к нескольким providers | Посредник либо собственная эксплуатация gateway |

## Публичные референсы

- [Claude Platform и первый API call](https://platform.claude.com/docs/en/home).
- [Обзор моделей Claude](https://platform.claude.com/docs/en/about-claude/models/overview).
- [Messages API reference](https://platform.claude.com/docs/en/api/messages).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; официальная документация содержит quickstart и code samples.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-claude-api.md) | Пробовать Claude API | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Claude Platform](https://platform.claude.com/docs/en/home).
- [Модели Claude](https://platform.claude.com/docs/en/about-claude/models/overview).

- [Context Engineering Anthropic](../../../docs/sources/anthropic-context-engineering.md) — на 29.09.2025 авторами описаны очистка результатов инструментов и публичная бета memory tool; актуальные условия API необходимо сверять отдельно.
