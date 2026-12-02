---
title: Eclipse LemMinX
slug: lemminx
category: tools
status: candidate
tags: [xml, xsd, lsp, validation, eclipse, open-source]
homepage: https://github.com/eclipse-lemminx/lemminx
license: EPL-2.0
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Eclipse XML Language Server с XSD validation, completion, hover, formatting, rename и extensions.
---

# Eclipse LemMinX

## Что это

XML Language Server от Eclipse под EPL-2.0, основанный на LSP4J и Xerces. Поддерживает
completion, code actions, document highlights/links/symbols, folding, formatting, hover,
range formatting и rename. XML Schema используется для validation, completion и hover.
Сервер расширяется дополнительными validators и assistance.

LemMinX работает в VS Code через Red Hat XML extension, Eclipse, Theia, Vim/Neovim и Emacs.
Существуют Java и native-image варианты сборки. Spring-specific или XSD-specific поведение
зависит от extensions и корректно настроенных schema locations.

## Какую проблему решает

Даёт семантическую работу с XML и XSD вне полной IDE: находит ошибки структуры, помогает
с элементами и атрибутами и поддерживает навигацию. Подходит для Maven, configuration,
SOAP/XML и enterprise schemas, где plain text недостаточно.

## Место в текущем стеке

Дополняет JVM tooling и может использоваться рядом с
[Java and Kotlin by IntelliJ IDEA](../intellij-java-kotlin-lsp/), но является отдельным XML LSP.
Для XML в build/config files его диагностику нужно отличать от Java compiler diagnostics.

## Как используем

Пока не используем. Гипотеза — XML project с XSD, namespaces и broken constraints для проверки
completion, validation, hover и formatting. Сравнить с IntelliJ XML и `xmllint`; отдельно
проверить offline schema resolution и extension requirements.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **Eclipse LemMinX** | Local LSP/native; EPL-2.0 | XSD-aware LSP, extensions и несколько editor clients | Java/runtime и schema/extension configuration |
| IntelliJ IDEA XML | Local IDE; Community/Ultimate | Глубокие XML inspections и project integrations | Не standalone LSP для внешнего tooling |
| Red Hat XML для VS Code | Local extension; open source | Готовая упаковка LemMinX и настройки VS Code | Использует тот же LemMinX, не отдельный engine |
| xmllint | Local CLI; MIT | Быстрая детерминированная XSD validation и formatting | Нет interactive LSP completion/navigation |

## Публичные референсы

- [Репозиторий, возможности и сборка](https://github.com/eclipse-lemminx/lemminx).
- [Red Hat VS Code XML extension](https://github.com/redhat-developer/vscode-xml).
- [Лицензия EPL-2.0](https://github.com/eclipse-lemminx/lemminx/blob/main/LICENSE).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; репозиторий содержит build и client integration сценарии.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-lemminx.md) | Пробовать Eclipse LemMinX | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Исходный код](https://github.com/eclipse-lemminx/lemminx).
- [VS Code XML](https://github.com/redhat-developer/vscode-xml).
