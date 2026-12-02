---
title: Podman
slug: podman
category: tools
status: candidate
tags: [containers, docker, rootless, daemonless, linux-vm, macos, sandbox, agent-sandbox, kubernetes, local-llm, open-source]
homepage: https://podman.io/
license: Apache-2.0
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Open-source daemonless/rootless движок OCI-контейнеров и подов с Docker-совместимым CLI/API; на macOS — через podman machine, есть GPU (Vulkan) и Podman AI Lab.
---

# Podman

## Что это

Open-source инструмент для управления OCI-контейнерами и подами (Apache-2.0).
Входит в проект Podman Container Tools (Podman, Buildah, Skopeo) — CNCF
Sandbox с 2025-01-21; репозиторий переехал в организацию
`podman-container-tools`. GUI — отдельный проект Podman Desktop (Apache-2.0).
Последние релизы на момент добавления: Podman `v6.2.1` (2026-11-24),
Podman Desktop `v1.31.0` (2026-11-18). Сами мы его ещё не запускали.

Ключевое (по документации проекта):

- **без демона**, rootless-контейнеры не получают больше прав, чем запустивший
  их пользователь; rootless-сеть через pasta;
- **Docker-совместимый CLI и REST API**; Podman Desktop на macOS по умолчанию
  включает совместимость с `/var/run/docker.sock` для сторонних Docker-инструментов;
- `podman compose` — тонкая обёртка над внешним `docker-compose` или
  `podman-compose`, направленным на сокет Podman;
- **Kubernetes-YAML:** `podman kube play/generate/down/apply`, нативные поды;
- **Quadlet** — управление контейнерами, подами, сетями, томами как
  systemd-юнитами (актуально для Linux-хостов).

macOS: `podman machine` запускает Linux-VM; провайдеры — **libkrun** (по
умолчанию) и **applehv** (через vfkit). Rosetta — только на applehv (arm64),
по умолчанию выключена. **GPU:** на Apple Silicon с libkrun — виртуализированный
GPU (Venus/Vulkan → Metal), только Vulkan compute, без рендеринга; нужен образ
с патченым Mesa.

AI-экосистема вокруг проекта:

- **Podman AI Lab** — расширение Podman Desktop (Apache-2.0): каталог моделей,
  inference-серверы, playground, рецепты;
- **RamaLama** (`containers/ramalama`, MIT) — запуск локальных моделей «на
  языке контейнеров».

## Какую проблему решает

1. **Контейнерный рантайм без лицензионных платежей и закрытого кода**,
   одинаковый на macOS, Linux и Windows — альтернатива Docker Desktop
   и OrbStack.
2. **Песочница для агентов с минимальными правами** — rootless/daemonless
   модель снижает ущерб, если агент в контейнере выполнит лишнее.
   Официальной документации именно по сандбоксингу AI-агентов не нашли
   (нет данных) — основание только общая модель rootless-изоляции.
3. **Локальные LLM в контейнерах с GPU на Mac** — через libkrun + Vulkan,
   AI Lab или RamaLama (чего нет у OrbStack).

## Как используем

Пока не используем. **Гипотезы:**

- рантайм для контейнеров-песочниц агентов (Claude Code / Codex в режиме
  без подтверждений) с пробросом только рабочей копии репозитория,
  в т. ч. на Linux-машинах и CI, где OrbStack недоступен;
- запуск локальных моделей (RamaLama / AI Lab) для офлайн-экспериментов
  и задач с чувствительным кодом.

Границы (предполагаемые):

- на macOS контейнеры всё равно работают в VM — производительность файловой
  системы и сети нужно мерить;
- совместимость с Docker-экосистемой неполная: compose через внешний
  инструмент, отдельные Docker-специфичные фичи могут не работать;
- поддержка devcontainers официально не задокументирована (не проверяли);
- GPU на Mac — только Vulkan compute и только с libkrun; CUDA-образы не
  подойдут.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-podman.md) | Пробовать Podman | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- Сайт: https://podman.io/
- Репозиторий: https://github.com/podman-container-tools/podman
- Релизы: https://github.com/podman-container-tools/podman/releases
- CNCF: https://www.cncf.io/projects/podman-container-tools/
- Podman Desktop: https://github.com/podman-desktop/podman-desktop
- Docker-совместимость: https://podman-desktop.io/docs/migrating-from-docker/managing-docker-compatibility
- GPU на macOS: https://podman-desktop.io/docs/podman/gpu
- Podman AI Lab: https://podman-desktop.io/docs/ai-lab
- RamaLama: https://github.com/containers/ramalama
- Альтернатива в каталоге: [OrbStack](../orbstack/README.md)
