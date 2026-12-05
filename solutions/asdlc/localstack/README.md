---
title: LocalStack
slug: localstack
category: asdlc
status: candidate
tags: [aws, emulation, integration-testing, ci-cd, infrastructure-as-code, mcp]
homepage: https://www.localstack.cloud/
license: Поддерживаемый образ по условиям подписки, архив Community под Apache-2.0
version_tested:
added: 2026-12-04
review_by: 2027-03-04
summary: Эмулятор сервисов AWS для локальных интеграционных тестов, проверки инфраструктуры как кода и запуска в CI.
---

# LocalStack

## Что это

LocalStack for AWS запускается в контейнере на машине разработчика или в CI. Приложение и средства подготовки инфраструктуры обращаются к локальному AWS-совместимому endpoint. Документированы S3, SQS, Lambda, DynamoDB и другие сервисы. Доступность операций и полнота поведения зависят от сервиса, версии и плана. [Обзор](https://docs.localstack.cloud/aws/getting-started/), [планы и покрытие](https://docs.localstack.cloud/aws/licensing/).

С 23 марта 2026 года поставщик поддерживает единый образ с активацией через Auth Token. Hobby предназначен для некоммерческого использования. Для коммерческой разработки и командного CI поставщик предлагает платные планы. В документации для CI предусмотрен отдельный токен рабочего пространства. Репозиторий прежней Community Edition под Apache-2.0 архивирован. [Объявление о поставке](https://blog.localstack.cloud/2026-upcoming-pricing-changes/), [тарифы](https://www.localstack.cloud/pricing), [токены](https://docs.localstack.cloud/aws/getting-started/auth-token/), [архив Community](https://github.com/localstack/localstack).

## Какую проблему решает

Позволяет поднимать чистые тестовые ресурсы при каждом прогоне, проверять работу приложения через привычный AWS SDK и раньше обнаруживать ошибки в интеграциях. Для кодовых агентов документация описывает MCP и навыки для локальной подготовки окружения. Критичные сценарии с IAM, поведением сервисов и региональными особенностями следует проверять также в AWS. [CI Integration](https://docs.localstack.cloud/aws/getting-started/ci-cd/), [AI & Agent Workflows](https://docs.localstack.cloud/aws/getting-started/ai-workflows/), [проверки в AWS](https://docs.aws.amazon.com/lambda/latest/dg/testing-guide.html).

## Как используем

Пока не используем. Гипотеза пилота — запустить тесты синтетического сервиса, который сохраняет объект в S3 и отдельно отправляет событие в очередь SQS. Прогнать те же сценарии в LocalStack, AWS Emulator и тестовом аккаунте AWS. Закрепить версии образа и SDK. Для актуального образа отдельно проверить сетевые требования активации, скачивание зависимостей и доступность запуска без внешнего доступа в нужной редакции. [Требования к сети и offline](https://docs.localstack.cloud/aws/getting-started/faq/).

## Альтернативы

- **AWS Emulator** — локальная эмуляция AWS от AWS без отдельной платы за эмулятор. Полнота операций зависит от сервиса и версии, есть ограничения по изоляции регионов и аккаунтов. [Документация AWS Emulator](https://docs.aws.amazon.com/emulator/latest/userguide/what-is-service.html), [оценка соответствия](https://docs.aws.amazon.com/emulator/latest/userguide/fidelity.html).
- **Moto** — Python-библиотека с отдельным HTTP-режимом, доступным и другим SDK. Подходит для проверок конкретных вызовов. Нужные операции следует сверять с перечнем реализованных сервисов. [Server mode](https://docs.getmoto.org/en/latest/docs/server_mode.html), [покрытие сервисов](https://docs.getmoto.org/en/latest/docs/services/index.html).
- **Тестовый аккаунт AWS** — проверяет поведение реальных сервисов. Требует управления доступом, затратами и удалением ресурсов после каждого запуска. [Руководство AWS по тестированию](https://docs.aws.amazon.com/lambda/latest/dg/testing-guide.html).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-localstack.md) | Проверить эмуляцию AWS в интеграционных тестах | proposed |

## Результаты

Собственных измерений нет. См. [results.md](results.md).

## Ссылки

- [Документация LocalStack for AWS](https://docs.localstack.cloud/aws/getting-started/).
- Покрытие операций для [S3](https://docs.localstack.cloud/aws/services/s3/) и [SQS](https://docs.localstack.cloud/aws/services/sqs/).
- [Актуальная поставка и условия](https://www.localstack.cloud/pricing).
