---
title: Claude Agent SDK
slug: claude-agent-sdk
category: frameworks
status: candidate
tags: [agent-harness, sdk, hooks, mcp, permissions, sessions]
homepage: https://platform.claude.com/docs/en/agent-sdk/overview
license: Commercial terms; component licenses vary
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: SDK для программного harness поверх Claude Code с инструментами, hooks, разрешениями, сессиями и MCP.
---

# Claude Agent SDK

## Что это

Python и TypeScript SDK для встраивания агентного цикла Claude Code в приложения.
Предоставляет одноразовые запросы и интерактивный клиент, built-in tools, custom tools,
hooks, permissions, subagents, session resume/fork и MCP. Python-пакет поставляет
совместимый Claude Code CLI, версии SDK и CLI нужно учитывать раздельно.

Использование SDK регулируется Commercial Terms of Service; отдельные компоненты могут
иметь собственные лицензии. Некорректно описывать весь SDK как permissive open source
только из-за публичного репозитория.

## Какую проблему решает

Позволяет получить готовый harness внутри backend или automation вместо самостоятельной
реализации tool loop, управления разрешениями, компактификации и восстановления сессий.
Hooks дают детерминированные проверки вокруг действий модели.

## Место в текущем стеке

Программное дополнение [Claude Code](../../agents/claude-code/), а не отдельный
пользовательский CLI. Для provider-neutral orchestration альтернативами служат
[LangGraph](../../orchestration/langgraph/) и
[Microsoft Agent Framework](../../orchestration/microsoft-agent-framework/);
инструменты подключаются через [MCP](../model-context-protocol/).

## Как используем

Пока не используем. Гипотеза пилота — небольшой internal agent с allowlist инструментов,
hook, запрещающим опасные команды, и возобновляемой сессией. Зафиксировать версии SDK/CLI,
проверить условия передачи данных и не считать allowlist полной sandbox.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **Claude Agent SDK** | Embedded SDK + bundled CLI + cloud models; commercial terms | Готовый Claude Code loop, hooks, sessions, MCP | Привязка к Claude и версиям CLI; service conditions отдельно |
| OpenAI Agents SDK | Embedded SDK + model providers; MIT | Tools, handoffs, guardrails и tracing в OpenAI-экосистеме | Требует собственной интеграции runtime и хранения |
| Microsoft Agent Framework | Library/self-hosted + Foundry; MIT | Python/.NET/Go, workflows, middleware и OTel | Больше архитектурных решений на стороне приложения |
| LangGraph | Library/self-hosted + commercial platform; MIT core | Явный state graph, checkpointing и human-in-the-loop | Ниже уровень готового coding harness |
| Собственный tool loop | Собственный код и выбранные модели | Максимум контроля и минимальные зависимости | Нужно реализовать permissions, recovery, compaction и evals |

## Публичные референсы

- [Официальный обзор Agent SDK](https://platform.claude.com/docs/en/agent-sdk/overview).
- [Python SDK, quickstart и примеры hooks/MCP](https://github.com/anthropics/claude-agent-sdk-python).
- [TypeScript SDK](https://github.com/anthropics/claude-agent-sdk-typescript).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; официальные репозитории содержат quickstart и streaming examples.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-claude-agent-sdk.md) | Пробовать Claude Agent SDK | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Руководство по разрешениям](https://platform.claude.com/docs/en/agent-sdk/permissions).
- [Python SDK и условия использования](https://github.com/anthropics/claude-agent-sdk-python#license-and-terms).
