---
title: Groovy Language Server
slug: groovy-language-server
category: tools
status: candidate
tags: [groovy, lsp, jvm, code-completion, open-source]
homepage: https://github.com/GroovyLanguageServer/groovy-language-server
license: Apache-2.0
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Apache-2.0 LSP для Groovy с completion, navigation, references, rename и classpath configuration.
---

# Groovy Language Server

## Что это

Open-source language server для Groovy под Apache-2.0. Реализует completion, definition,
document/workspace symbols, hover, references, rename, signature help и type definition.
Поддерживает настройку JDK и дополнительного classpath для анализа зависимостей.

Изначально разработан для Moonshine IDE, но может работать в других LSP-редакторах.
В репозитории есть примеры VS Code и Sublime Text. Набор возможностей заметно уже полной
Groovy/Grails поддержки IntelliJ IDEA, поэтому паритет не предполагается.

## Какую проблему решает

Даёт базовую семантическую навигацию и редактирование Groovy в LSP-совместимых инструментах
без запуска полной IDE. Полезен для Jenkinsfile, Gradle/Groovy и небольших scripts, если
их конкретные DSL-поведение проверяется на реальном проекте.

## Место в текущем стеке

Может дополнять Java tooling, но [Eclipse JDT LS или IntelliJ Java LSP](../intellij-java-kotlin-lsp/)
не заменяет специализированный Groovy analysis. Для полного Grails/DSL и глубоких рефакторингов
IntelliJ IDEA остаётся эталоном. Отладка требует отдельного DAP/инструмента.

## Как используем

Пока не используем. Гипотеза — standalone server на Groovy classes, Gradle scripts и Jenkinsfile
с явным classpath. Проверить diagnostics, references и rename на проектных DSL; при отсутствии
критичных возможностей использовать IntelliJ IDEA, а не ожидать их от LSP.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **Groovy Language Server** | Local LSP; Apache-2.0 | Специализированный Groovy LSP и настраиваемый classpath | Ограниченный feature set и editor integration |
| IntelliJ IDEA | Local IDE; Community/Ultimate | Глубокий Groovy/Grails analysis и рефакторинги | Не LSP server для стороннего tooling |
| Eclipse Groovy | Local Eclipse IDE/plugins; open source | Groovy compiler и Eclipse-интеграция | Привязка к Eclipse, не standalone LSP |
| JDT LS без Groovy plugin | Local LSP; EPL-2.0 | Зрелый Java analysis и build systems | Не обеспечивает полноценный Groovy LSP |

## Публичные референсы

- [Репозиторий, возможности, build и run](https://github.com/GroovyLanguageServer/groovy-language-server).
- [Пример VS Code extension](https://github.com/GroovyLanguageServer/groovy-language-server/tree/master/vscode-extension).
- [Открытые issues и ограничения](https://github.com/GroovyLanguageServer/groovy-language-server/issues).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; репозиторий содержит editor integration examples.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-groovy-language-server.md) | Пробовать Groovy Language Server | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Исходный код и лицензия](https://github.com/GroovyLanguageServer/groovy-language-server).
- [Документация Apache Groovy](https://groovy-lang.org/documentation.html).
