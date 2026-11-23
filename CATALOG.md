# Каталог решений

<!-- Сгенерировано scripts/catalog.py — не редактировать вручную. -->

Всего: **11** · adopted: 1 · evaluating: 5 · candidate: 5

## tools

| Решение | Статус | Описание | Теги | ADR | Применений | Пересмотр |
|---------|--------|----------|------|-----|------------|-----------|
| [RTK (Rust Token Killer)](solutions/tools/rtk/) | `adopted` | CLI-прокси на Rust, который через хук переписывает shell-команды агента и сжимает их вывод до попадания в контекст. | claude-code, token-optimization, context-management, hooks, cli, rust | 2 | 1 | 2027-02-23 |
| [Claude Code](solutions/tools/claude-code/) | `evaluating` | Агентный ассистент Anthropic для разработки — терминал, IDE, desktop, веб, Slack и CI — с CLAUDE.md, хуками, скиллами, сабагентами, плагинами и MCP. | coding-agent, cli, ide, mcp, hooks, skills, subagents, anthropic | 1 | 0 | 2026-12-23 |
| [Kimi (Moonshot AI)](solutions/tools/kimi/) | `evaluating` | Модели Kimi (K3, K3.1 Pro, открытые веса K3/K2.x) и агент Kimi Code CLI от Moonshot AI; есть Anthropic-совместимый endpoint для Claude Code. | model-provider, open-weight, coding-agent, anthropic-compatible-api, claude-code, moonshot | 1 | 0 | 2026-12-23 |
| [mise](solutions/tools/mise/) | `evaluating` | Менеджер версий dev-инструментов, переменных окружения и задач из одного mise.toml — с MCP-сервером и хуком для Claude Code. | dev-environment, java, node, toolchain, task-runner, mcp, claude-code, hooks, cli, rust | 1 | 0 | 2026-12-21 |
| [OpenAI Codex](solutions/tools/codex/) | `evaluating` | Агент для разработки от OpenAI — open source CLI, IDE-расширение, desktop и облачные задачи — включён в планы ChatGPT, умеет ревью PR. | coding-agent, cli, ide, cloud-agent, code-review, mcp, openai, rust | 1 | 0 | 2026-12-23 |
| [Z.ai (GLM)](solutions/tools/zai/) | `evaluating` | Модели GLM (GLM-5.x, открытые веса) от Z.ai и подписка GLM Coding Plan для Claude Code, Codex, Cline и других агентов через Anthropic-совместимый endpoint. | model-provider, open-weight, anthropic-compatible-api, claude-code, coding-plan, zhipu | 1 | 0 | 2026-12-23 |
| [AMD Strix Halo (Ryzen AI Max)](solutions/tools/strix-halo/) | `candidate` | x86-платформа AMD Ryzen AI Max (до 16 ядер Zen 5, iGPU 40 CU, до 128 ГБ общей памяти, до 96 ГБ под графику) для локального инференса крупных LLM. | hardware, local-inference, unified-memory, amd, rocm, self-hosted | 1 | 0 | 2027-02-21 |
| [Mac mini](solutions/tools/mac-mini/) | `candidate` | Компактный Mac на Apple Silicon (M6 до 32 ГБ, M5 Pro до 64 ГБ общей памяти, 307 ГБ/с) для локального инференса небольших и средних LLM и кластеризации по Thunderbolt 5. | hardware, local-inference, unified-memory, apple-silicon, clustering, self-hosted | 1 | 0 | 2027-02-21 |
| [NVIDIA DGX Spark](solutions/tools/dgx-spark/) | `candidate` | Настольный AI-суперкомпьютер NVIDIA на GB10 Grace Blackwell (128 ГБ общей памяти, 273 ГБ/с, CUDA-стек, кластер до 4 узлов по ConnectX-7). | hardware, local-inference, unified-memory, nvidia, cuda, clustering, self-hosted | 1 | 0 | 2027-02-21 |
| [Serena](solutions/tools/serena/) | `candidate` | MCP-сервер, дающий агенту IDE-подобный поиск и правку кода на уровне символов через language servers (LSP) или платный JetBrains-плагин. | mcp-server, lsp, code-navigation, refactoring, claude-code, context-retrieval, python | 1 | 0 | 2027-02-21 |
| [Zoekt](solutions/tools/zoekt/) | `candidate` | Быстрый триграммный поиск по исходному коду (regex, фильтры по репо/файлам/символам) для больших и многорепозиторных кодовых баз. | code-search, context-retrieval, trigram-index, self-hosted, go | 1 | 0 | 2027-02-21 |

## frameworks

_пусто_

## agents

_пусто_

## orchestration

_пусто_

## asdlc

_пусто_

## practices

_пусто_
