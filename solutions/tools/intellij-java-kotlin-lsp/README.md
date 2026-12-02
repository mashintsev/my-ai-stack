---
title: Java and Kotlin by IntelliJ IDEA
slug: intellij-java-kotlin-lsp
category: tools
status: candidate
tags: [java, kotlin, lsp, intellij-idea, maven, gradle, bazel]
homepage: https://www.jetbrains.com/idea/extension/
license: Proprietary; IntelliJ IDEA Ultimate after trial
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Официальный IntelliJ LSP для Java и смешанных Kotlin-проектов с рефакторингами, build systems и DAP.
---

# Java and Kotlin by IntelliJ IDEA

## Что это

Официальное расширение JetBrains с LSP server для VS Code, Cursor и совместимых редакторов.
Переносит Java и Kotlin language intelligence из IntelliJ IDEA: completion, navigation,
code analysis, refactorings и editor assistance. Поддерживает смешанные проекты, Maven,
Gradle и Bazel, а также run/debug через DAP.

Это ближайший к IntelliJ IDEA вариант из рассмотренных, но не полная замена desktop IDE.
После 30-дневного trial требуется подписка IntelliJ IDEA Ultimate. Первичный import и indexing
могут ограничивать code insight до завершения анализа проекта.

## Какую проблему решает

Даёт единую IntelliJ-семантику разработчикам и LSP-совместимым инструментам вне desktop IDEA.
Особенно полезен для смешанных Java/Kotlin и больших build-system проектов, где basic text
search не обеспечивает корректную навигацию и рефакторинг.

## Место в текущем стеке

Может работать в [Visual Studio Code](../visual-studio-code/) и
[Cursor](../cursor/). Для чистого Kotlin есть бесплатный [Kotlin LSP](../kotlin-lsp/);
для Java без подписки основная альтернатива — Eclipse JDT LS. Поддержку конкретного
terminal-агента нужно проверять отдельно, не предполагая её из наличия LSP.

## Как используем

Пока не используем. Гипотеза — сравнить с Eclipse JDT LS на Maven/Gradle проекте:
import, diagnostics, references, rename, refactorings, tests и DAP. Зафиксировать время
индексации, расхождения quick fixes и лицензионные требования до production rollout.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **Java & Kotlin by IntelliJ IDEA** | Local extension/LSP; proprietary, Ultimate after trial | IntelliJ semantics, mixed projects, Bazel и DAP | Подписка, VS Code surfaces и indexing |
| Eclipse JDT Language Server | Local LSP; EPL-2.0 | Зрелый бесплатный Java LSP, Maven/Gradle и Java 25 | Eclipse-модель, нет полного паритета с IDEA |
| IntelliJ IDEA desktop | Local IDE; Community/Ultimate | Наиболее полная JetBrains-функциональность | Не LSP-компонент для стороннего редактора |
| Kotlin LSP | Local LSP; Apache-2.0 sources + proprietary parts | Официальный бесплатный Kotlin на IntelliJ-технологиях | Только Kotlin, Alpha, не замена Java LSP |

## Публичные референсы

- [Официальная страница расширения](https://www.jetbrains.com/idea/extension/).
- [Архитектура и возможности](https://www.jetbrains.com/help/intellij-vscode/About-instance.html).
- [Установка, trial и первый import](https://www.jetbrains.com/help/intellij-vscode/get_started_vs_code.html).
- [Анонс Java/Kotlin LSP и лицензирование](https://blog.jetbrains.com/idea/2026/08/intellij-idea-goes-lsp/).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; официальный quickstart указан выше.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-intellij-java-kotlin-lsp.md) | Пробовать Java and Kotlin by IntelliJ IDEA | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Документация расширения](https://www.jetbrains.com/help/intellij-vscode/).
- [Visual Studio Marketplace](https://marketplace.visualstudio.com/items?itemName=JetBrains.intellij-server).
