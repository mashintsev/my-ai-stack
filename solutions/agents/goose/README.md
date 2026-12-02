---
title: goose
slug: goose
category: agents
status: candidate
tags: [agent-harness, coding-agent, mcp, acp, local-llm, open-source]
homepage: https://github.com/aaif-goose/goose
license: Apache-2.0
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Открытый локальный агент и переиспользуемый runtime с MCP/ACP, выбором моделей и desktop/CLI-поверхностями.
---

# goose

## Что это

Открытый агент под Apache-2.0 для разработки, исследования, автоматизации и анализа
данных. Работает как desktop или CLI, подключает инструменты через MCP, поддерживает
локальные и hosted-модели. Через Agent Client Protocol готовый goose можно встроить
как backend в собственное приложение.

В том же репозитории развивается oi-kit — компоненты state machine, tools, providers
и context management для собственного harness. oi-kit находится в alpha; зрелость
готового goose нельзя автоматически переносить на эту библиотеку.

## Какую проблему решает

Закрывает промежуток между готовым coding CLI и самостоятельным построением агента:
можно начать с desktop/CLI, затем подключить ACP или собрать специализированный runtime,
сохранив контроль над интерфейсом, политиками и хранением.

## Место в текущем стеке

Конкурирует с [OpenCode](../opencode/) и [OpenHands](../openhands/), а через MCP
использует тот же слой инструментов, что и [Claude Code](../claude-code/). Для сложного
workflow вокруг агента потребуется отдельная оркестрация, например
[LangGraph](../../orchestration/langgraph/) или [Temporal](../../orchestration/temporal/).

## Как используем

Пока не используем. Гипотеза — сначала оценить готовый CLI на coding-задачах с MCP,
затем отдельно проверить ACP-интеграцию. oi-kit рассматривать только как эксперимент
с зафиксированной версией, а не как стабильную основу production.

При интеграции через ACP клиент запускает `goose acp` и получает поток
ответов, действия инструментов и запросы разрешений. В пилоте проверить,
что клиент передаёт отказ в разрешении и может продолжить сохранённую сессию.
[Руководство по ACP](https://goose-docs.ai/docs/oi-kit/acp/).

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **goose** | Local CLI/desktop, ACP backend; Apache-2.0 | MCP/ACP, local models, путь от агента к runtime | oi-kit alpha; собственные политики и storage остаются на приложении |
| OpenCode | Local CLI/desktop; MIT | Простой открытый coding-agent и выбор provider | Меньше акцент на embeddable runtime; desktop beta |
| OpenHands | Self-hosted; MIT | Агентная платформа и sandbox | Больше инфраструктуры для развёртывания |
| Claude Code | Local clients + cloud service; proprietary | Зрелый harness, hooks и skills | Proprietary и provider lock-in |
| Aider | Local CLI; Apache-2.0 | Git-ориентированная простота и local models | Нет сопоставимого общего agent runtime |

## Публичные референсы

- [Репозиторий, архитектура goose и oi-kit](https://github.com/aaif-goose/goose).
- [Официальная документация](https://goose-docs.ai/).
- [Quickstart](https://github.com/aaif-goose/goose#use-goose).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; в репозитории приведены quickstart, demos и ACP-сценарий.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-goose.md) | Пробовать goose | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Исходный код и лицензия](https://github.com/aaif-goose/goose).
- [Подключение инструментов по MCP](https://github.com/aaif-goose/goose#use-goose).
