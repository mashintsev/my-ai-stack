---
id: ADR-minimax-0001
title: Пробовать MiniMax M3
status: proposed        # proposed | accepted | rejected | superseded
date: 2026-11-25
supersedes:
superseded_by:
---

# ADR-minimax-0001: Пробовать MiniMax M3

## Контекст

Whitepaper (с. 139) называет MiniMax M3 open-source self-hosted вариантом. Веса и
локальный inference доступны, но Community License содержит коммерческие условия и
use restrictions.

## Рассмотренные варианты

1. **MiniMax M3** — 1M и multimodal с дополнительными лицензионными условиями.
2. **GLM-5.2** — MIT self-hosted для длинных coding-задач.
3. **DeepSeek V4.1 Flash** — MIT multimodal self-hosted.
4. **Qwen4-Max** — proprietary hosted multimodal.

## Решение

Предлагается пилот только после юридической проверки Community License и выполнения
требований уведомления/авторизации. При неприемлемых условиях выбрать MIT-вариант.

## Критерии успеха

- Условия коммерческого использования письменно признаны допустимыми.
- Требуемые уведомление и атрибуция реализованы.
- Качество multimodal/coding и ресурсы сравнены с MIT-альтернативой.
- Self-hosted контур подтверждён сетевым аудитом.

## Последствия

- Плюсы: открытые веса и длинный мультимодальный контекст.
- Минусы / риски: лицензионные обязанности, GPU и запрещённые применения.
- Что нужно сделать: legal review до загрузки production-данных.

## Пересмотр

После лицензионной проверки или пилота, не позднее 2027-02-23, либо при смене лицензии.
