---
title: VS Code Language Servers
slug: vscode-langservers-extracted
category: tools
status: candidate
tags: [html, css, lsp, vscode, emmet, open-source]
homepage: https://github.com/microsoft/vscode
license: MIT
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Извлечённые из VS Code MIT language servers для HTML и CSS с completion, validation и document features.
---

# VS Code Language Servers

## Что это

Пакет `vscode-langservers-extracted` с HTML, CSS, JSON и ESLint language servers, извлечёнными
из VS Code. Для задачи используются `vscode-html-language-server` и
`vscode-css-language-server`: они предоставляют completion, symbols, navigation, validation,
formatting и другие HTML/CSS document features с семантикой VS Code.

Пакет распространяется под MIT и устанавливается через npm. HTML и CSS объединены в одну
карточку, поскольку поставляются одним upstream-пакетом. React/TypeScript к нему не относится;
Tailwind IntelliSense, Emmet и framework-specific analysis являются отдельными дополнениями.

## Какую проблему решает

Даёт готовую HTML/CSS-семантику вне полной VS Code installation и избавляет от написания
собственных parser/completion компонентов. Обеспечивает единый developer experience в разных
LSP-compatible редакторах.

## Место в текущем стеке

Дополняет [vtsls](../vtsls/) для web-проектов: TypeScript/JSX обслуживается отдельно, HTML и
CSS — этими серверами. [Visual Studio Code](../visual-studio-code/) уже содержит близкую
встроенную реализацию; standalone пакет нужен другим LSP clients и agent tooling.

## Как используем

Пока не используем. Гипотеза — standalone HTML/CSS servers на шаблонах, JSX-related HTML,
CSS/SCSS и внешних stylesheets. Проверить validation, navigation, formatting и поведение на
проектных framework conventions; не ожидать JetBrains-specific inspections без отдельных plugins.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **VS Code Language Servers** | Local LSP; MIT | Официальная VS Code HTML/CSS-семантика и standalone CLI | Нет полной JetBrains/framework-specific логики |
| VS Code built-in HTML/CSS | Local IDE; MIT code + Microsoft product terms | Те же возможности без отдельной установки | Не standalone server для произвольного клиента |
| WebStorm | Local IDE; proprietary | JetBrains web inspections и framework integrations | Не LSP server для стороннего tooling |
| Собственные HTML/CSS services | Embedded libraries; MIT | Прямая интеграция языковых сервисов в приложение | Нужно реализовать LSP transport и lifecycle |

## Публичные референсы

- [npm-пакет, команды и лицензия](https://www.npmjs.com/package/vscode-langservers-extracted).
- [Исходный код VS Code](https://github.com/microsoft/vscode).
- [HTML language features в VS Code](https://github.com/microsoft/vscode/tree/main/extensions/html-language-features).
- [CSS language features в VS Code](https://github.com/microsoft/vscode/tree/main/extensions/css-language-features).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; npm README содержит команды запуска.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-vscode-langservers-extracted.md) | Пробовать VS Code Language Servers | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Исходный код](https://github.com/microsoft/vscode).
- [npm](https://www.npmjs.com/package/vscode-langservers-extracted).
