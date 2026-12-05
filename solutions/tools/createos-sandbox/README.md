---
title: CreateOS Sandbox
slug: createos-sandbox
category: tools
status: candidate
tags: [sandbox, microvm, firecracker, code-execution, snapshots, self-hosted]
homepage: https://createos.sh/products/sandbox
license: Apache-2.0 для серверного репозитория, отдельные компоненты на своих условиях
version_tested:
added: 2026-12-04
review_by: 2027-03-04
summary: Программно управляемые Firecracker microVM для временных задач, с файлами, командами, паузой и восстановлением.
---

# CreateOS Sandbox

## Что это

Linux microVM, которыми управляют через HTTP API, SDK или CLI. В публичном серверном коде есть control plane, сервис хоста и гостевой агент. Хосту нужен Linux с KVM. Поставщик предлагает облачные регионы EU и US и корпоративный вариант размещения на собственной инфраструктуре. Лицензия серверного репозитория Apache-2.0 с отдельными условиями для eBPF-компонентов. [Репозиторий и лицензии](https://github.com/NodeOps-app/createos-sandbox#license), [self-hosting](https://createos.sh/docs/Sandbox/Self-Hosting/).

## Какую проблему решает

Даёт отдельную среду для запуска, чтения артефактов и уничтожения рабочего состояния. Пауза и восстановление позволяют продолжить работу позднее. Стоимость памяти и диска при паузе следует учитывать отдельно. Путь запуска и сравнение платформ описаны в [продуктовом разборе](../../../docs/products/createos.md).

## Как используем

Пока не используем. Гипотеза пилота — прогон тестов синтетического приложения в одноразовой microVM с измерением готовности, восстановления и затрат. Сравнить с [Daytona](../daytona/), [E2B](../e2b/) и локальным исполнителем.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-createos-sandbox.md) | Проверить временную среду для тестов | proposed |

## Результаты

Собственных измерений нет. См. [results.md](results.md).

## Ссылки

- [Документация Sandbox](https://createos.sh/docs/Sandbox/Overview/).
- [Лимиты и тарификация](https://createos.sh/docs/Sandbox/Limits/).
