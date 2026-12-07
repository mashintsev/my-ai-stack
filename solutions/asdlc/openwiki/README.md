---
title: OpenWiki
slug: openwiki
category: asdlc
status: candidate
tags: [codebase, documentation, deepagents, knowledge-base]
homepage: https://docs.langchain.com/oss/openwiki/overview
license: MIT
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: CLI LangChain для генерации и обновления Markdown-вики, которую используют coding-агенты.
---

# OpenWiki

## Что это

CLI LangChain на базе Deep Agents. В режиме Code создаёт и обновляет
Markdown в `openwiki/` и управляемый блок в `AGENTS.md`, который
направляет coding-агента к вики. Механизм Grounded Claims связывает
проверяемые утверждения с исходниками и хранит служебные данные отдельно
от текста. Режим Personal работает с отдельной базой знаний.
[Обзор OpenWiki](https://docs.langchain.com/oss/openwiki/overview),
[режим Code и Grounded Claims](https://docs.langchain.com/oss/openwiki/code-mode).

## Какую проблему решает

Уменьшает повторное изучение одной кодовой базы за счёт обновляемого контекста, общего для нескольких агентов.

## Как используем

Гипотеза пилота — сравнить ответы одного агента с вики и без неё на одной
ревизии синтетического репозитория. После изменения кода обновить вики,
проверить связанные утверждения и просмотреть diff Markdown в Git.
Для регулярного применения отдельно оценить запуск обновлений из CI.
[Интеграции с агентами](https://docs.langchain.com/oss/openwiki/integrations),
[автоматическое обновление](https://docs.langchain.com/oss/openwiki/automate-updates).

## Альтернативы

- [DeepWiki-Open](../deepwiki-open/) — веб-вики и Q&A с самостоятельным размещением.
- [DeepWiki](../deepwiki/) — готовая веб-вики и MCP Cognition для публичных GitHub-репозиториев.
- [Git](../../tools/git/) — ручное сопровождение Markdown с историей изменений.

Связи между компонентами и признаки распространённости альтернатив приведены
в [обзоре стека](../../../docs/langchain-stack.md).

## Адаптация и примеры

См. [заметки об адаптации](adapted/README.md) и [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-openwiki.md) | Пробовать OpenWiki | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Документация OpenWiki](https://docs.langchain.com/oss/openwiki/overview).
- [Репозиторий и лицензия](https://github.com/langchain-ai/openwiki).

Внешний контекст: [Thoughtworks Technology Radar, Vol. 35](../../../docs/sources/thoughtworks-technology-radar-vol-35.md) — OpenWiki (Trial, № 83). Рекомендации автора не меняют наш статус или результаты.

### Актуальность и утверждение

Практика Docs-as-Code связывает обновление документации с изменением кода; автоматически сгенерированный текст — кандидат на проверку, а не новое действующее знание. См. [Agent-ready ADR](../../practices/agent-ready-adr/README.md).

Источник: [Pragmatic KM Guide](../../../docs/sources/pragmatic-km-guide.md).
