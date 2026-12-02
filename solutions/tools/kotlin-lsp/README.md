---
title: Kotlin Language Server
slug: kotlin-lsp
category: tools
status: candidate
tags: [kotlin, lsp, jetbrains, intellij-idea, gradle, maven]
homepage: https://kotlinlang.org/docs/kotlin-lsp.html
license: Apache-2.0 sources; proprietary components
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Официальный JetBrains LSP для Kotlin на IntelliJ-технологиях с completion, diagnostics и refactorings.
---

# Kotlin Language Server

## Что это

Официальная реализация Kotlin LSP от JetBrains, основанная на IntelliJ IDEA, Kotlin plugin,
JetBrains AIR и Fleet. Поддерживает актуальные версии Kotlin, IntelliJ-powered completion,
diagnostics, quick fixes, semantic highlighting, organize imports, rename, formatting,
documentation hover, call hierarchy и folding.

Есть standalone CLI и официальные VS Code/Open VSX extensions. Gradle, включая KMP, и Maven
поддерживаются; Android Gradle Plugin пока экспериментален. Проект находится в Alpha,
а репозиторий — read-only mirror с Apache-2.0 исходниками и proprietary компонентами.

## Какую проблему решает

Даёт официальную Kotlin-семантику IntelliJ вне desktop IDE без обязательной Ultimate
подписки. Подходит для LSP-редакторов и tooling, где community server уступает в актуальности
и глубине анализа.

## Место в текущем стеке

Основной выбор для чистого Kotlin. Для смешанного Java/Kotlin, Bazel и DAP ближе
[Java and Kotlin by IntelliJ IDEA](../intellij-java-kotlin-lsp/) с Ultimate-лицензией.
Может использоваться в [Visual Studio Code](../visual-studio-code/) и других LSP clients.

## Как используем

Пока не используем. Гипотеза — standalone `kotlin-lsp` на Gradle/KMP проекте с проверкой
completion, diagnostics, references, rename и formatting. Сравнить с IntelliJ extension
и community `fwcd/kotlin-language-server`; не считать Alpha стабильной production базой без фиксации версии.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **Kotlin LSP** | Local LSP/CLI; Apache-2.0 sources + proprietary parts | Официальный IntelliJ-powered Kotlin, Gradle/KMP/Maven | Alpha, AGP experimental и частично закрытые компоненты |
| Java & Kotlin by IntelliJ IDEA | Local extension/LSP; Ultimate after trial | Смешанные проекты, Bazel и DAP | Подписка и VS Code surfaces |
| fwcd/kotlin-language-server | Local LSP; community open source | Completion, diagnostics, symbols и editor integrations | Требует сопровождающих; зависит от internal compiler APIs |
| IntelliJ IDEA desktop | Local IDE; Community/Ultimate | Полная Kotlin поддержка и отладка | Не LSP-компонент для внешнего tooling |

## Публичные референсы

- [Официальная документация и возможности](https://kotlinlang.org/docs/kotlin-lsp.html).
- [Репозиторий, CLI и статус Alpha](https://github.com/Kotlin/kotlin-lsp).
- [Релизы и standalone-сборки](https://github.com/Kotlin/kotlin-lsp/releases).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; официальные VS Code и CLI quickstarts указаны выше.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-kotlin-lsp.md) | Пробовать Kotlin Language Server | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Документация Kotlin LSP](https://kotlinlang.org/docs/kotlin-lsp.html).
- [Исходный код и лицензия](https://github.com/Kotlin/kotlin-lsp).
