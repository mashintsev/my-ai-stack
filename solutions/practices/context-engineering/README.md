---
title: Context Engineering
slug: context-engineering
category: practices
status: candidate
tags: [context-engineering, context-management, retrieval, compaction, agent-memory, agent-evals]
homepage: https://www.anthropic.com/research/effective-context-engineering-for-ai-agents
license: Практика, отдельная лицензия не указана
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Управление составом рабочего контекста LLM с учётом релевантности, ограничений и сохранения состояния задачи.
---

# Context Engineering

## Что это

В отличие от редактирования инструкций модели, подход охватывает весь
набор сведений, доступных при выводе. Большое окно само по себе не гарантирует
качества использования информации.

В инженерной статье Anthropic выделены выбор инструкций и примеров, набор
инструментов, получение сведений по мере необходимости, сокращение истории
(compaction), заметки вне контекста и изоляция контекстов специалистов.

## Какую проблему решает

Уменьшает риск перегрузки неактуальными материалами и потери важных требований
при работе с длинной историей. Объём токенов — не самостоятельный критерий
успеха: важны качество ответа и сохранность существенных фактов.

## Как используем

Пока не используем как отдельную измеренную практику. Предлагаемый пилот —
анализ синтетических текстов и подготовка документации с фиксированными
источниками и ручной проверкой. Проверяем достаточность инструкций, точность
ссылок, сохранение требований после сокращения истории и доступ только к
разрешённым материалам. Сравниваем полный заранее собранный пакет с выборочной
выдачей; отдельно учитываем задержку поиска и стоимость повторного чтения.

## Смежные решения

| Решение | Роль |
|---|---|
| [CAFE(S)](../cafes/README.md) | Проверка качества полученного контекста |
| [Длинный цикл работы агента](../long-horizon-agent-loop/README.md) | Архитектура выполнения многошаговой задачи |
| [Agent Skills Best Practices](../skills-best-practices/README.md) | Качество и организация загружаемых инструкций |
| [Hindsight](../../frameworks/hindsight/README.md), [Mem0](../../frameworks/mem0/README.md), [LangMem](../../frameworks/langmem/README.md) | Отдельные реализации памяти, не обязательные для метода |
| [Claude Code](../../tools/claude-code/README.md) | Пример применения, приведённый авторами |

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-context-engineering.md) | Проверить управление контекстом на задачах анализа документов | proposed |

## Результаты

Собственных измерений нет. См. [results.md](results.md).

## Ссылки

- [Инженерная статья Anthropic, 29.09.2025](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents).
- [Разбор источника](../../../docs/sources/anthropic-context-engineering.md).

Внешний контекст: [Thoughtworks Technology Radar, Vol. 35](../../../docs/sources/thoughtworks-technology-radar-vol-35.md) — Progressive context disclosure (Adopt, № 5); Subagents for better context management (Trial, № 21); AI-driven documentation sprawl (Caution, № 39). Рекомендации автора не меняют наш статус или результаты.

### Качество корпуса и выдача

Для RAG полезно отделить подготовку корпуса от формирования рабочего контекста: [RAG Knowledge Governance](../rag-knowledge-governance/README.md) отвечает за версии, владельцев и область применения; [Structure-aware chunking](../structure-aware-chunking/README.md) — за границы и происхождение фрагментов.

Источник: [Pragmatic KM Guide](../../../docs/sources/pragmatic-km-guide.md).
