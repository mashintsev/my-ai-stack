---
title: Visual Studio Code
slug: visual-studio-code
category: tools
status: candidate
tags: [ide, extensions, mcp, developer-experience, aipdlc]
homepage: https://code.visualstudio.com/
license: MIT (Code-OSS), Proprietary (Microsoft build)
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Расширяемая IDE как developer-first поверхность для агентов, MCP и корпоративных политик.
---

# Visual Studio Code

## Что это

Расширяемый редактор с поддержкой Git, отладки, Dev Containers, MCP и AI-агентов.
Исходный Code-OSS распространяется по MIT; сборка Microsoft имеет отдельную
лицензию и дополнительные сервисы.

## Какую проблему решает

Даёт знакомую поверхность, в которой агентные действия встраиваются в редактирование,
просмотр diff, запуск тестов и командную работу без смены основной IDE.

## Рекомендация whitepaper

Раздел 4.1, с. 72, включает расширения VS Code в уровень опыта разработчика. В
разделе 8.7, с. 145, VS Code с open-source AI-расширениями назван одним из путей
локализации; конкретные расширения не закреплены.

## Как используем

Пока отдельный сценарий не пилотировался. Предполагается сравнить managed
AI-расширения и self-hosted агентов с одинаковыми политиками доступа, MCP и
изоляцией Dev Containers.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение |
|---|---|---|---|
| **VS Code** | Desktop; MIT Code-OSS / proprietary build | Огромная экосистема, Dev Containers, политики | AI-функции зависят от внешних сервисов |
| Cursor | Desktop / cloud AI; proprietary | Более интегрированный agentic workflow | Стоимость и облачная зависимость |
| JetBrains IDE | Desktop; commercial, community варианты | Глубокая языковая семантика и рефакторинг | AI-возможности различаются по продуктам и подписке |
| Zed | Desktop; open-source editor | Производительность и открытая разработка | Меньше экосистема корпоративных расширений |

## Публичные референсы

- [Официальная документация и AI-сценарии](https://code.visualstudio.com/docs).
- [Dev Containers](https://code.visualstudio.com/docs/devcontainers/containers).
- [Настройка MCP](https://code.visualstudio.com/docs/copilot/customization/mcp-servers).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; официальные руководства указаны выше.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-visual-studio-code.md) | Пробовать Visual Studio Code | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [AI-Disrupt PDLC whitepaper, разделы 4.1 и 8.7, с. 72 и 145](https://aipdlc.ru/documents/ru/whitepaper_full_ru.pdf).
- [Репозиторий Code-OSS](https://github.com/microsoft/vscode).
