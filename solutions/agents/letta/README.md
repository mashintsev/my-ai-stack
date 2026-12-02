---
title: Letta
slug: letta
category: agents
status: candidate
tags: [agent-memory, stateful-agent, agent-harness, self-hosted, open-source]
homepage: https://docs.letta.com/
license: Apache-2.0 (code; brand assets excluded)
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Открытый stateful agent runtime с долговременной памятью, CLI/App Server, каналами и managed Cloud.
---

# Letta

## Что это

Платформа stateful agents с памятью и сохранением идентичности между сессиями. Актуальный
Letta Code включает agent harness, terminal UI, App Server, channels и runtime для
desktop/web. Есть Agent SDK и managed Letta Cloud; полный runtime можно запускать у себя.
Код распространяется под Apache-2.0, но названия и brand assets исключены из лицензии.

Репозиторий `letta-ai/letta` указывает на актуальный код в `letta-ai/letta-code`;
ветка `archive` содержит retired V1 API server. Для новых сценариев нельзя смешивать
документацию и возможности текущего runtime с архивной V1.

## Какую проблему решает

Объединяет исполнение агента и долговременное состояние: память не добавляется отдельным
RAG-сервисом, а становится частью жизненного цикла агента. Это уменьшает интеграционную
работу для персональных assistants, coworkers и повторяемых задач.

## Место в текущем стеке

Пересекается с [Claude Code](../claude-code/) и [goose](../goose/) как harness, а с
[Mem0](../../frameworks/mem0/) и [LangMem](../../frameworks/langmem/) — как память.
[Slack](../../tools/slack/) и другие каналы служат интерфейсами; для сложной внешней
оркестрации может потребоваться [Temporal](../../orchestration/temporal/).

## Как используем

Пока не используем. Гипотеза — stateful assistant с сохранением пользовательского контекста
между перезапусками и сравнением со связкой обычный harness + Mem0. Проверить экспорт и
удаление памяти, изоляцию пользователей и совместимость выбранного model provider.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **Letta** | Local/self-hosted App Server или Cloud; Apache-2.0 | Stateful runtime, память, channels и SDK в одном контуре | Навязывает runtime; V1 архивна, brand assets исключены |
| Mem0 | Memory library/server/managed; Apache-2.0 OSS | Можно добавить к существующему агенту | Не заменяет harness и workflow |
| LangMem | Embedded library; MIT | Контроль memory operations и LangGraph integration | Runtime, каналы и operations реализуются отдельно |
| Graphiti | Self-hosted library; Apache-2.0 | Temporal graph и provenance | Нужны собственные agent runtime и сервис |
| Claude Agent SDK | Embedded harness + cloud models; commercial terms | Coding tools, hooks и sessions | Память и продуктовый lifecycle требуют отдельного проектирования |

## Публичные референсы

- [Официальная документация и сценарии](https://docs.letta.com/).
- [Актуальный исходный код Letta Code](https://github.com/letta-ai/letta-code).
- [Репозиторий Letta с указанием текущего и архивного кода](https://github.com/letta-ai/letta).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; документация содержит quickstart для CLI, channels и Agent SDK.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-letta.md) | Пробовать Letta | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Сайт Letta](https://www.letta.com/).
- [Лицензия актуального runtime](https://github.com/letta-ai/letta-code/blob/main/LICENSE).
