---
title: Serena
slug: serena
category: tools
status: candidate
tags: [mcp-server, lsp, code-navigation, refactoring, claude-code, context-retrieval, python]
homepage: https://github.com/oraios/serena
license: GPL-3.0-or-later (приложение) + MIT (SolidLSP)
version_tested:
added: 2026-11-23
review_by: 2027-02-21
summary: MCP-сервер, дающий агенту IDE-подобный поиск и правку кода на уровне символов через language servers (LSP) или платный JetBrains-плагин.
---

# Serena

## Что это

Open source MCP-тулкит от Oraios AI — «the IDE for your coding agent».
Даёт агенту семантические операции на уровне символов: поиск, ссылки,
реализации, правку и рефакторинг. Бэкенды: language servers (LSP, бесплатно,
по умолчанию) или платный Serena JetBrains Plugin (есть пробный период).
Лицензия: приложение — GPL-3.0-or-later, `src/solidlsp` — MIT. Последний
релиз — v2.1.0; в v2 появился REPL-интерфейс (один инструмент, выполняющий
Python против фасадов Serena), классический набор инструментов сохранён.

Ключевые инструменты:

- символы: `find_symbol`, `find_referencing_symbols`, `find_declaration`,
  `find_implementations`, `get_symbols_overview`, `rename_symbol`,
  `replace_symbol_body`, `insert_after_symbol`/`insert_before_symbol`,
  `safe_delete_symbol`, `get_diagnostics_for_file`;
- память проекта (`write_memory`, `read_memory` …) — отключаемая;
- `onboarding` — изучение структуры проекта, команд сборки и тестов;
- базовые (`read_file`, `search_for_pattern`, `execute_shell_command` …) —
  в контексте Claude Code / Codex по умолчанию отключены, т.к. дублируют
  встроенные.

Языки: 40+, в т.ч. Java, Kotlin (pre-alpha официальный Kotlin LS, «some
issues may appear»), TypeScript/JavaScript (typescript-language-server).
Language server для Java можно подготовить только при установленном JDK.

Подключение к Claude Code: установка `uv tool install -p 3.13 serena-agent`
+ `serena init`, затем `serena setup claude-code` или
`claude mcp add --scope user serena -- serena start-mcp-server --context claude-code --project-from-cwd`.
Вендор предупреждает: не ставить через маркетплейсы MCP/плагинов (устаревшие
команды). При медленном старте — `MCP_TIMEOUT`.

Безопасность и приватность (по документации):

- модель угроз: доверенные машина, LLM и репозиторий; полная защита — только
  песочница (рекомендуется Docker);
- `read_only` проекта в REPL-интерфейсе не enforced — код в REPL может
  менять файлы; исключение инструментов работает только в tool-интерфейсе;
- language servers скачиваются автоматически: закреплённые версии, SHA256,
  allowlist хостов;
- анонимная телеметрия при старте (версия, ОС, интерфейс, бэкенд, контекст),
  без данных проекта; отключается `SERENA_USAGE_REPORTING=false`.

Заявления вендора (не проверены нами): агент работает «faster, more
efficiently and more reliably», символьная правка «much more token-efficient».

## Какую проблему решает

Без семантики агент ищет код текстом (`grep`/`rg`), читает файлы целиком и
правит строковыми заменами. На больших Java/Kotlin/TS-проектах это даёт
шумный поиск, пропущенные места использования при рефакторинге и много
прочитанного лишнего кода. Serena даёт точные references/implementations и
правку по символу, как в IDE.

## Как используем

Установлен локально (v1.7.0, отстаёт от актуальной 2.x); в Claude Code как
MCP-сервер не подключён. Гипотеза:

- подключить в контексте `claude-code` к Java/Kotlin и TS-проектам;
- использовать для навигации по символам и рефакторинга (rename, поиск
  ссылок), а не для чтения файлов и shell — это остаётся встроенным;
- память Serena отключить, если её дублирует `AGENTS.md`;
- для кросс-репозиторного поиска — не Serena, а индексный поиск (см. Zoekt).

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-serena.md) | Пробовать Serena | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- Репозиторий: https://github.com/oraios/serena
- Документация: https://oraios.github.io/serena/
- Языки: https://oraios.github.io/serena/01-about/020_programming-languages.html
- Инструменты: https://oraios.github.io/serena/01-about/035_tools.html
- Клиенты (Claude Code и др.): https://oraios.github.io/serena/02-usage/030_clients.html
- Безопасность: https://oraios.github.io/serena/02-usage/070_security.html
- Приватность/телеметрия: https://oraios.github.io/serena/01-about/070_privacy.html
- Релизы: https://github.com/oraios/serena/releases
