---
title: CreateOS
slug: createos
category: asdlc
status: candidate
tags: [deployment, paas, ci-cd, mcp, agent-workflows, model-routing]
homepage: https://createos.sh/products
license: Коммерческая платформа, лицензии публичных компонентов различаются
version_tested:
added: 2026-12-04
review_by: 2027-03-04
summary: Платформа для сборки и публикации приложений из GitHub, образа или архива через браузер, CLI и MCP.
---

# CreateOS

## Что это

Платформа для развёртывания приложений и агентных сценариев. Build & Deploy публикует приложение из репозитория, контейнерного образа или архива. CLI и MCP дают программный доступ к операциям проекта. Studio и AI Gateway описаны в [продуктовом разборе](../../../docs/products/createos.md). [CreateOS Docs](https://createos.sh/docs/).

## Какую проблему решает

Соединяет исходник, сборку, настройки окружения и просмотр результата. API и CLI позволяют повторять операции из CI. Для временного исполнения задач агента есть отдельный [CreateOS Sandbox](../../tools/createos-sandbox/).

## Как используем

Пока не используем. Гипотеза пилота — публикация синтетического веб-сервиса из Git и повторное развёртывание предыдущей ревизии без ручной правки окружения. Сравнение с существующим CI и контейнерной площадкой. Условия корпоративного размещения проверяем отдельно от облачного запуска.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-createos.md) | Проверить развёртывание тестового приложения | proposed |

## Результаты

Собственных измерений нет. См. [results.md](results.md).

## Ссылки

- [Build & Deploy](https://createos.sh/docs/Build-Deploy/Deploy/).
- [Исходники CLI](https://github.com/NodeOps-app/createos-cli).
- [Платформа и корпоративная поставка](https://createos.sh/products).
