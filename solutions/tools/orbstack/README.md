---
title: OrbStack
slug: orbstack
category: tools
status: candidate
tags: [containers, docker, linux-vm, macos, sandbox, agent-sandbox, kubernetes, devcontainers]
homepage: https://orbstack.dev/
license: Proprietary (free for personal use; commercial use requires Pro)
version_tested: 2.2.5
added: 2026-11-25
review_by: 2027-02-23
summary: Лёгкая замена Docker Desktop на macOS — Docker-движок, Linux-машины и Kubernetes в одной VM; изолированные машины для запуска AI-агентов.
---

# OrbStack

## Что это

Закрытое (с отдельными open-source компонентами) приложение для macOS, которое
запускает Docker-контейнеры, Linux-машины и одноузловой Kubernetes. Позиционируется
как drop-in замена Docker Desktop. Только macOS (Apple Silicon и Intel),
минимальная версия по FAQ — macOS 14.

Архитектура (по документации вендора):

- одна лёгкая Linux-VM с общим ядром (сравнивается с WSL 2); Linux-машины
  делят это ядро и запускают полноценный init (systemd);
- немодифицированный Docker engine; в комплекте docker CLI, Compose, buildx,
  создаётся docker context `orbstack`, при наличии прав — симлинк
  `/var/run/docker.sock`;
- встроенный single-node Kubernetes (`orb start k8s`), сервисы доступны с хоста;
- Rosetta для x86-образов на Apple Silicon;
- домены `*.orb.local` для контейнеров, compose-сервисов и машин с автоматическим HTTPS; <!-- anon-ok: стандартный суффикс OrbStack -->
- свой сетевой стек, DNS проксируется в macOS (VPN-настройки работают);
- файлы через VirtioFS: Mac в Linux — `/mnt/mac`, Linux на Mac — `~/OrbStack`;
- CLI `orb` (`create`, `clone`, `export`, `config`, …), может работать без GUI.

Лицензирование: бесплатно только для личного некоммерческого использования;
коммерческое использование — тариф Pro, $8 за пользователя в месяц
($96 в год); Enterprise (SAML SSO, оплата по счёту) — по запросу.
Последний релиз на момент добавления — `v2.2.5` (2026-10-23).

## Какую проблему решает

1. **Тяжёлый Docker Desktop на Mac** — потребление CPU/памяти/батареи, медленный
   старт, медленная файловая система в bind-mount.
2. **Где запускать агентов, которые сами исполняют shell-команды.** Режим
   isolated machines (`orb create --isolated ubuntu <name>`): нет доступа к
   файловой системе Mac, сети хоста и SSH-агенту по умолчанию; папки
   пробрасываются явно через `--mount`, `--isolate-network` закрывает и связь
   с другими машинами. Документация прямо называет сценарий «AI-агенты,
   самостоятельно выполняющие shell-команды» и непроверенные npm/PyPI-скрипты.

**Заявления вендора (не наши измерения):** фоновая нагрузка на CPU < 0,1% на
Apple Silicon, < 10 МБ на диске после установки, запуск «за секунды»; в одном
бенчмарке 2023 г. настройка окружения заняла 17 мин против 45 мин у Docker Desktop.

## Как используем

Установлен у автора каталога как локальный Docker-движок (активный docker
context `orbstack`, версия 2.2.5). Метрик пока не собирали.

**Гипотезы для AI-сценариев:**

- isolated machine как песочница для автономных прогонов агентов
  (Claude Code / Codex в режиме без подтверждений) с пробросом только
  рабочей копии репозитория;
- devcontainers для агентов — должны работать «из коробки», т. к. движок
  Docker немодифицирован (формулировка FAQ, не проверяли).

Границы и ограничения:

- изоляция — **не полная граница безопасности**: общее ядро; для вредоносного
  кода вендор сам рекомендует полноценную VM;
- обычные (не isolated) машины не изолированы: passwordless sudo и
  проброс SSH-агента;
- GPU не поддерживается (в планах) — локальные LLM внутри не запускать;
- только macOS — для команд со смешанными ОС нужен второй вариант;
- для рабочего использования нужна платная лицензия Pro.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-orbstack.md) | Пробовать OrbStack | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- Сайт: https://orbstack.dev/
- Тарифы: https://orbstack.dev/pricing
- Документация: https://docs.orbstack.dev/
- Архитектура: https://docs.orbstack.dev/architecture
- Изолированные машины: https://docs.orbstack.dev/machines/isolated
- FAQ (лицензия, ограничения, GPU): https://docs.orbstack.dev/faq
- Release notes: https://docs.orbstack.dev/release-notes
- Альтернатива в каталоге: [Podman](../podman/README.md)
