---
title: vtsls
slug: vtsls
category: tools
status: candidate
tags: [typescript, javascript, react, jsx, tsx, lsp, open-source]
homepage: https://github.com/yioneko/vtsls
license: MIT
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: LSP wrapper официального VS Code TypeScript extension для JavaScript, TypeScript, React JSX и TSX.
---

# vtsls

## Что это

MIT language server, оборачивающий TypeScript extension из VS Code с минимальными patches.
Поддерживает JavaScript, TypeScript, JSX и TSX: completion, diagnostics, navigation,
code actions, organize imports, refactorings, project config и выбор workspace TypeScript SDK.
React отдельного сервера не требует — JSX/TSX обслуживается тем же TypeScript service.

Проект стремится повторять возможности VS Code, но автор прямо обозначает best-effort
надёжность и client-specific commands. Некоторые refactorings и rename-file operations требуют
специальной поддержки клиента. Debug и test UI не входят в стандартный LSP.

## Какую проблему решает

Переносит зрелую TypeScript/JavaScript-семантику VS Code в Neovim и другие LSP clients.
Даёт более полный набор code actions, чем базовый text search, и единый сервер для React,
JavaScript и TypeScript без трёх отдельных реализаций.

## Место в текущем стеке

Может использоваться в LSP-compatible редакторах и agent tooling, включая интеграции рядом с
[Visual Studio Code](../visual-studio-code/). Для Vue/Svelte/Astro нужны собственные language
servers, а ESLint и framework plugins настраиваются отдельно.

## Как используем

Пока не используем. Гипотеза — `vtsls --stdio` на React TypeScript проекте с workspace SDK.
Проверить diagnostics, auto-import, rename, extract/move refactorings и update paths on rename.
Сравнить с `typescript-language-server` на большом monorepo и лимитах tsserver memory.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **vtsls** | Local LSP; MIT | Почти VS Code-native TypeScript features и refactorings | Best-effort wrapper; client-specific commands и память tsserver |
| typescript-language-server | Local LSP; Apache-2.0 + MIT parts | Зрелая обёртка tsserver и широкая editor support | Меньше часть VS Code extension-specific возможностей |
| WebStorm | Local IDE; proprietary | Глубокая JetBrains JS/TS/React поддержка | Не LSP server для стороннего tooling |
| Прямой tsserver | Local process; TypeScript license | Официальный TypeScript service без дополнительного wrapper | Нужен собственный LSP adapter и protocol handling |

## Публичные референсы

- [Репозиторий, LSP features и troubleshooting](https://github.com/yioneko/vtsls).
- [npm-пакет `@vtsls/language-server`](https://www.npmjs.com/package/@vtsls/language-server).
- [Конфигурация и client-specific ограничения](https://github.com/yioneko/vtsls#configuration).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; репозиторий содержит install и editor integration.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-vtsls.md) | Пробовать vtsls | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Исходный код и лицензия](https://github.com/yioneko/vtsls).
- [TypeScript documentation](https://www.typescriptlang.org/docs/).
