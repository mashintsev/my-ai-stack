# Каталог решений

<!-- Сгенерировано scripts/catalog.py — не редактировать вручную. -->

Всего: **135** · candidate: 135

## tools

| Решение | Статус | Описание | Теги | ADR | Применений | Пересмотр |
|---------|--------|----------|------|-----|------------|-----------|
| [1Password](solutions/tools/1password/) | `candidate` | Коммерческий менеджер секретов с CLI, Service Accounts и self-hosted Connect API для apps и агентов. | secrets, credentials, service-accounts, cli, kubernetes, proprietary | 1 | 0 | 2027-02-24 |
| [Amazon S3](solutions/tools/amazon-s3/) | `candidate` | Объектное хранилище с Object Lock для неизменяемого архива журналов агентных сессий. | object-storage, audit, worm, object-lock, idp, aipdlc | 1 | 0 | 2027-02-23 |
| [Apache APISIX](solutions/tools/apisix/) | `candidate` | Открытый API и AI gateway на NGINX/etcd с динамической маршрутизацией, hot-loaded plugins и Kubernetes ingress. | api-gateway, ai-gateway, reverse-proxy, dynamic-routing, kubernetes, open-source | 1 | 0 | 2027-02-24 |
| [Arize Phoenix](solutions/tools/phoenix/) | `candidate` | Наблюдаемость и оценка LLM-приложений с OpenTelemetry, датасетами и экспериментами. | observability, evals, opentelemetry, playground | 1 | 0 | 2027-02-24 |
| [Atlassian Rovo](solutions/tools/rovo/) | `candidate` | Объединяет поиск по подключённым источникам, чат и агентов для работы с корпоративными знаниями. | enterprise-search, agents | 1 | 0 | 2027-03-02 |
| [Atlassian Rovo MCP Server](solutions/tools/rovo-mcp-server/) | `candidate` | Предоставляет MCP-клиентам инструменты для работы с данными Atlassian Cloud. | mcp, context | 1 | 0 | 2027-03-02 |
| [Atlassian Teamwork Graph](solutions/tools/teamwork-graph/) | `candidate` | Связывает задачи, документы, людей и действия из подключённых источников с учётом прав доступа. | knowledge-graph, context | 1 | 0 | 2027-03-02 |
| [Backstage](solutions/tools/backstage/) | `candidate` | Портал разработчика с каталогом компонентов, владельцев и связей между системами. | developer-portal, catalog, inventory, governance | 1 | 0 | 2027-02-24 |
| [Baserow](solutions/tools/baserow/) | `candidate` | Open-core no-code database и data backbone с API, приложениями, автоматизациями и self-hosted deployment. | database, no-code, data-backbone, internal-tools, self-hosted | 1 | 0 | 2027-02-23 |
| [Braintrust](solutions/tools/braintrust/) | `candidate` | Платформа трассировки и оценки с ассистентом Loop для исследования проблем и подготовки evals. | evals, observability, datasets, agent-improvement | 1 | 0 | 2027-02-24 |
| [Caveman](solutions/tools/caveman/) | `candidate` | Навык для кратких ответов и локальный прокси для сокращения вывода инструментов coding-агентов. | agent-skills, local-proxy, context-compression, token-cost | 1 | 0 | 2027-03-02 |
| [Claude API](solutions/tools/claude-api/) | `candidate` | Managed API семейства Claude с прямым Messages access, tool calling и вариантами для coding и reasoning. | llm, anthropic, messages-api, tool-calling, coding-agent, managed | 1 | 0 | 2027-02-23 |
| [CodeGraph](solutions/tools/codegraph/) | `candidate` | Локальный предындексированный граф кода (tree-sitter + SQLite), который отдаёт агентам контекст через MCP вместо поиска grep/Read. | mcp, code-intelligence, knowledge-graph, context-engineering, claude-code, cursor, codex | 1 | 0 | 2027-02-22 |
| [Cotype Pro 2](solutions/tools/cotype-pro/) | `candidate` | Корпоративная русскоязычная LLM с on-prem поставкой, 128K контекстом и RAG-сценариями. | llm, russian-language, on-prem, enterprise, rag, aipdlc | 1 | 0 | 2027-02-23 |
| [Cursor](solutions/tools/cursor/) | `candidate` | Агентная IDE и CLI для разработки, параллельных coding-задач и интеграции с рабочими инструментами. | agentic-ide, coding-agent, developer-experience, mcp, aipdlc | 1 | 0 | 2027-02-23 |
| [Datadog Agent Observability](solutions/tools/datadog-agent-observability/) | `candidate` | Наблюдаемость агентов в Datadog с трассами, оценками и диагностикой в контексте APM. | observability, evals, apm, patterns | 1 | 0 | 2027-02-24 |
| [Daytona](solutions/tools/daytona/) | `candidate` | Программно управляемые среды запуска кода и инструментов для AI-агентов. | sandbox, code-execution, filesystem, snapshots | 1 | 0 | 2027-02-24 |
| [DeepSeek V4](solutions/tools/deepseek/) | `candidate` | Семейство LLM с 1M контекстом; self-hosted подтверждён для V4.1 Flash, V4 Pro доступен через API. | llm, open-weights, long-context, coding-agent, self-hosted, aipdlc | 1 | 0 | 2027-02-23 |
| [Docker MCP Gateway](solutions/tools/docker-mcp-gateway/) | `candidate` | Прокси Docker для управления MCP-серверами, их профилями и учётными данными. | mcp, tool-gateway, containers, credentials | 1 | 0 | 2027-02-24 |
| [E2B](solutions/tools/e2b/) | `candidate` | Изолированные среды исполнения для приложений и агентов с SDK для команд и файлов. | sandbox, code-execution, sdk, filesystem | 1 | 0 | 2027-02-24 |
| [Eclipse LemMinX](solutions/tools/lemminx/) | `candidate` | Eclipse XML Language Server с XSD validation, completion, hover, formatting, rename и extensions. | xml, xsd, lsp, validation, eclipse, open-source | 1 | 0 | 2027-02-24 |
| [GigaChat 3 Ultra](solutions/tools/gigachat/) | `candidate` | Русскоязычная LLM с API и parallel function calling; доступность для бизнеса ограничена. | llm, russian-language, api, tool-calling, aipdlc | 1 | 0 | 2027-02-23 |
| [GigaChat 4](solutions/tools/gigachat-4/) | `candidate` | Анонсированная русскоязычная 708B MoE LLM; для полного self-hosted инференса нужен GPU-кластер, а не рабочая станция. | llm, russian-language, moe, reasoning, pre-release | 1 | 0 | 2027-02-24 |
| [Git](solutions/tools/git/) | `candidate` | Распределённая система контроля версий для библиотеки паттернов и проверяемой истории изменений. | version-control, provenance, pattern-library, audit, aipdlc | 1 | 0 | 2027-02-23 |
| [GLM-5.2](solutions/tools/glm/) | `candidate` | Открытая MIT-модель для long-horizon задач с 1M контекстом и self-hosted inference. | llm, open-weights, mit, long-context, coding-agent, aipdlc | 1 | 0 | 2027-02-23 |
| [Google Cloud Agent Registry](solutions/tools/google-agent-registry/) | `candidate` | Управляемый реестр Google Cloud для поиска и инвентаризации агентов и инструментов. | agent-registry, mcp, inventory, governance | 1 | 0 | 2027-02-24 |
| [Grafana](solutions/tools/grafana/) | `candidate` | Панели, запросы и оповещения для метрик PDLC и телеметрии агентной платформы. | observability, dashboards, alerting, metrics, aipdlc | 1 | 0 | 2027-02-23 |
| [Groovy Language Server](solutions/tools/groovy-language-server/) | `candidate` | Apache-2.0 LSP для Groovy с completion, navigation, references, rename и classpath configuration. | groovy, lsp, jvm, code-completion, open-source | 1 | 0 | 2027-02-24 |
| [HashiCorp Vault](solutions/tools/vault/) | `candidate` | Централизованное управление секретами, динамическими доступами и аудитом для агентной платформы. | secrets, identity, security, audit, idp, aipdlc | 1 | 0 | 2027-02-23 |
| [Jaeger](solutions/tools/jaeger/) | `candidate` | Распределённая трассировка цепочек вызовов модели, инструментов, политик и проверок. | distributed-tracing, observability, opentelemetry, debugging, aipdlc | 1 | 0 | 2027-02-23 |
| [Java and Kotlin by IntelliJ IDEA](solutions/tools/intellij-java-kotlin-lsp/) | `candidate` | Официальный IntelliJ LSP для Java и смешанных Kotlin-проектов с рефакторингами, build systems и DAP. | java, kotlin, lsp, intellij-idea, maven, gradle, bazel | 1 | 0 | 2027-02-24 |
| [Keycloak](solutions/tools/keycloak/) | `candidate` | Self-hosted identity и access management с SSO, OIDC/OAuth2, federation и fine-grained authorization. | identity, sso, oidc, oauth2, authorization, self-hosted | 1 | 0 | 2027-02-23 |
| [Kimi](solutions/tools/kimi/) | `candidate` | Семейство Kimi с hosted K3.1 Pro, 1M контекстом, multimodal input и OpenAI/Anthropic-совместимыми API. | llm, multimodal, long-context, coding-agent, openai-compatible | 1 | 0 | 2027-02-23 |
| [Kong AI Gateway](solutions/tools/kong-ai-gateway/) | `candidate` | Шлюз моделей и агентных протоколов на платформе Kong с политиками и наблюдаемостью. | llm-gateway, mcp, policy, routing | 1 | 0 | 2027-02-24 |
| [Kotlin Language Server](solutions/tools/kotlin-lsp/) | `candidate` | Официальный JetBrains LSP для Kotlin на IntelliJ-технологиях с completion, diagnostics и refactorings. | kotlin, lsp, jetbrains, intellij-idea, gradle, maven | 1 | 0 | 2027-02-24 |
| [Kubernetes](solutions/tools/kubernetes/) | `candidate` | Платформа оркестрации контейнеров для изолированных агентных сессий, квот и автоматического восстановления. | kubernetes, containers, orchestration, agent-sandbox, idp, aipdlc | 1 | 0 | 2027-02-23 |
| [KurrentDB](solutions/tools/kurrentdb/) | `candidate` | Event-native база данных для хранения потоков событий и построения состояния, включая историю агентных сессий. | database, event-sourcing, event-streaming, agent-memory, persistence, self-hosted | 1 | 0 | 2027-03-01 |
| [Langfuse](solutions/tools/langfuse/) | `candidate` | Платформа с трассировкой, оценками, управлением промптами и AI Gateway. | observability, evals, llm-gateway, opentelemetry | 1 | 0 | 2027-02-24 |
| [LangSmith](solutions/tools/langsmith/) | `candidate` | Платформа LangChain для трассировки, оценки, развёртывания и управления агентами. | observability, evals, deployment, governance | 1 | 0 | 2027-02-24 |
| [LangSmith Agent Registry](solutions/tools/langsmith-agent-registry/) | `candidate` | Реестр агентов и их окружений, связывающий трассы, оценки, развёртывания и оповещения. | agent-registry, governance, inventory, langsmith | 1 | 0 | 2027-02-24 |
| [LangSmith LLM Gateway](solutions/tools/langsmith-llm-gateway/) | `candidate` | Шлюз вызовов моделей с маршрутизацией, политиками и трассировкой в LangSmith. | llm-gateway, routing, policy, tracing | 1 | 0 | 2027-02-24 |
| [LangSmith Observability](solutions/tools/langsmith-observability/) | `candidate` | Трассировка шагов агента, мониторинг задержек, ошибок и затрат в LangSmith. | observability, traces, latency, opentelemetry | 1 | 0 | 2027-02-24 |
| [LangSmith Sandboxes](solutions/tools/langsmith-sandboxes/) | `candidate` | Управляемые изолированные среды для команд, файлов и исполнения кода агентами. | sandbox, code-execution, filesystem, langsmith | 1 | 0 | 2027-02-24 |
| [LangSmith Studio](solutions/tools/langsmith-studio/) | `candidate` | Среда интерактивного запуска и отладки агентов через протокол Agent Server. | agent-debugging, graph, playground, langsmith | 1 | 0 | 2027-02-24 |
| [LangSmith Tool Gateway](solutions/tools/langsmith-tool-gateway/) | `candidate` | Управляемая точка доступа к инструментам MCP с учётными данными, политиками и аудитом. | mcp, tool-gateway, credentials, audit | 1 | 0 | 2027-02-24 |
| [Microsoft Foundry Control Plane](solutions/tools/foundry-control-plane/) | `candidate` | Контур Microsoft Foundry для инвентаризации, наблюдаемости и управления агентами. | agent-registry, inventory, governance, microsoft-foundry | 1 | 0 | 2027-02-24 |
| [Microsoft Teams](solutions/tools/microsoft-teams/) | `candidate` | Корпоративная chat-поверхность для агентных уведомлений, действий и подтверждений в контуре Microsoft 365. | chat-ops, agent-interface, collaboration, ag-ui, aipdlc | 1 | 0 | 2027-02-23 |
| [MiniMax M3](solutions/tools/minimax/) | `candidate` | Мультимодальная open-weight LLM с 1M контекстом и self-hosted inference, но community-лицензией. | llm, open-weights, multimodal, long-context, coding-agent, aipdlc | 1 | 0 | 2027-02-23 |
| [Neo4j](solutions/tools/neo4j/) | `candidate` | Графовая СУБД для связей между спецификациями, артефактами, политиками и результатами PDLC. | graph-database, knowledge-graph, context-engineering, idp, aipdlc | 1 | 0 | 2027-02-23 |
| [nginx](solutions/tools/nginx/) | `candidate` | Зрелый reverse proxy и web server для TLS termination, маршрутизации, кэша и балансировки платформенных сервисов. | reverse-proxy, tls, load-balancing, api-gateway, self-hosted | 1 | 0 | 2027-02-23 |
| [OrbStack](solutions/tools/orbstack/) | `candidate` | Лёгкая замена Docker Desktop на macOS — Docker-движок, Linux-машины и Kubernetes в одной VM; изолированные машины для запуска AI-агентов. | containers, docker, linux-vm, macos, sandbox, agent-sandbox, kubernetes, devcontainers | 1 | 0 | 2027-02-23 |
| [Plaud](solutions/tools/plaud/) | `candidate` | Диктофоны и приложение для расшифровки разговоров, подготовки заметок и экспорта аудио и текста. | audio, transcription, meeting-notes, hardware | 1 | 0 | 2027-03-02 |
| [Podman](solutions/tools/podman/) | `candidate` | Open-source daemonless/rootless движок OCI-контейнеров и подов с Docker-совместимым CLI/API; на macOS — через podman machine, есть GPU (Vulkan) и Podman AI Lab. | containers, docker, rootless, daemonless, linux-vm, macos, sandbox, agent-sandbox, kubernetes, local-llm, open-source | 1 | 0 | 2027-02-23 |
| [Portkey AI Gateway](solutions/tools/portkey/) | `candidate` | Шлюз моделей с единым API, fallback, ретраями и проверками запросов. | llm-gateway, routing, fallback, guardrails | 1 | 0 | 2027-02-24 |
| [PostgreSQL](solutions/tools/postgresql/) | `candidate` | Зрелая реляционная СУБД для метаданных, спецификаций, реестров и состояния агентной платформы. | database, sql, persistence, idp, aipdlc | 1 | 0 | 2027-02-23 |
| [Prometheus](solutions/tools/prometheus/) | `candidate` | Система сбора и хранения временных рядов, PromQL и оповещений для агентной инфраструктуры. | metrics, monitoring, alerting, timeseries, aipdlc | 1 | 0 | 2027-02-23 |
| [Qdrant](solutions/tools/qdrant/) | `candidate` | Векторная СУБД для семантического и гибридного поиска по спецификациям и паттернам. | vector-database, semantic-search, rag, context-engineering, aipdlc | 1 | 0 | 2027-02-23 |
| [Qwen 4](solutions/tools/qwen/) | `candidate` | Мультимодальная Qwen4-Max с 1M контекстом через API; self-hosted веса не подтверждены. | llm, multimodal, long-context, coding-agent, api, aipdlc | 1 | 0 | 2027-02-23 |
| [Redis](solutions/tools/redis/) | `candidate` | In-memory хранилище структур данных для горячего контекста и состояния активных агентных сессий. | cache, in-memory, session-context, vector-search, idp, aipdlc | 1 | 0 | 2027-02-23 |
| [Skillland](solutions/tools/skillland/) | `candidate` | Каталог навыков агентов с оценками по открытым правилам и инструментами проверки SKILL.md. | agent-skills, discovery, validation, security, developer-tools | 1 | 0 | 2027-03-02 |
| [Slack](solutions/tools/slack/) | `candidate` | ChatOps-поверхность для долгих агентных задач, уведомлений и запросов подтверждения. | chat-ops, agent-interface, collaboration, ag-ui, aipdlc | 1 | 0 | 2027-02-23 |
| [T-Pro 2.0](solutions/tools/t-pro/) | `candidate` | Открытая русскоязычная 33B LLM с прямым и reasoning-режимами для self-hosted сценариев. | llm, open-weights, russian-language, reasoning, self-hosted, aipdlc | 1 | 0 | 2027-02-23 |
| [Teamwork Graph CLI](solutions/tools/teamwork-graph-cli/) | `candidate` | Даёт агенту доступ из терминала к Teamwork Graph и облачным сервисам Atlassian. | cli, context | 1 | 0 | 2027-03-02 |
| [Telegram](solutions/tools/telegram/) | `candidate` | Внешний chat-канал для bot-уведомлений, действий и подтверждений через long polling или webhooks. | chat-ops, bot-api, notifications, long-polling, webhooks | 1 | 0 | 2027-02-23 |
| [Vaultwarden](solutions/tools/vaultwarden/) | `candidate` | Лёгкий self-hosted Bitwarden-compatible сервер на Rust для личных и небольших командных vaults. | password-manager, secrets, self-hosted, bitwarden-compatible, open-source | 1 | 0 | 2027-02-24 |
| [Visual Studio Code](solutions/tools/visual-studio-code/) | `candidate` | Расширяемая IDE как developer-first поверхность для агентов, MCP и корпоративных политик. | ide, extensions, mcp, developer-experience, aipdlc | 1 | 0 | 2027-02-23 |
| [VS Code Language Servers](solutions/tools/vscode-langservers-extracted/) | `candidate` | Извлечённые из VS Code MIT language servers для HTML и CSS с completion, validation и document features. | html, css, lsp, vscode, emmet, open-source | 1 | 0 | 2027-02-24 |
| [vtsls](solutions/tools/vtsls/) | `candidate` | LSP wrapper официального VS Code TypeScript extension для JavaScript, TypeScript, React JSX и TSX. | typescript, javascript, react, jsx, tsx, lsp, open-source | 1 | 0 | 2027-02-24 |
| [Weaviate](solutions/tools/weaviate/) | `candidate` | Векторная СУБД для хранения объектов и embeddings, семантического поиска и RAG. | vector-database, semantic-search, rag, context-engineering, aipdlc | 1 | 0 | 2027-02-23 |
| [YandexGPT 5.1 Pro](solutions/tools/yandexgpt/) | `candidate` | Hosted LLM с явным model URI, 32K контекстом и OpenAI-совместимым API. | llm, russian-language, api, openai-compatible, aipdlc | 1 | 0 | 2027-02-23 |

## frameworks

| Решение | Статус | Описание | Теги | ADR | Применений | Пересмотр |
|---------|--------|----------|------|-----|------------|-----------|
| [AG-UI](solutions/frameworks/ag-ui/) | `candidate` | Открытый event-based протокол между агентным backend и пользовательским интерфейсом. | agent-ui, protocol, events, human-in-the-loop, aipdlc | 1 | 0 | 2027-02-23 |
| [Agent2Agent Protocol](solutions/frameworks/a2a-protocol/) | `candidate` | Открытый протокол обнаружения, сообщений и делегирования задач между независимыми агентами. | a2a, protocol, multi-agent, interoperability, orchestration, aipdlc | 1 | 0 | 2027-02-23 |
| [Claude Agent SDK](solutions/frameworks/claude-agent-sdk/) | `candidate` | SDK для программного harness поверх Claude Code с инструментами, hooks, разрешениями, сессиями и MCP. | agent-harness, sdk, hooks, mcp, permissions, sessions | 1 | 0 | 2027-02-23 |
| [Deep Agents](solutions/frameworks/deepagents/) | `candidate` | MIT agent harness поверх LangGraph с persistence, subagents, filesystem, context management и skills. | agent-harness, langgraph, persistence, subagents, filesystem, open-source | 1 | 0 | 2027-02-23 |
| [Google Agent Development Kit](solutions/frameworks/google-adk/) | `candidate` | SDK Google для агентов, workflow и локальной отладки взаимодействий. | agent-sdk, workflows, multi-agent, debugging | 1 | 0 | 2027-02-24 |
| [Graphiti](solutions/frameworks/graphiti/) | `candidate` | Открытый framework для temporal context graphs с историей фактов, provenance и гибридным поиском. | agent-memory, temporal-graph, knowledge-graph, provenance, neo4j | 1 | 0 | 2027-02-23 |
| [Haystack](solutions/frameworks/haystack/) | `candidate` | Python-фреймворк для компонентных RAG-пайплайнов, поиска и агентов. | rag, pipelines, retrieval, agent-sdk | 1 | 0 | 2027-02-24 |
| [Hugging Face Inference Providers](solutions/frameworks/huggingface-inference-providers/) | `candidate` | Managed inference для open models с HF token, provider selection, fallbacks и OpenAI-compatible chat API. | llm-gateway, inference, open-models, openai-compatible, managed | 1 | 0 | 2027-02-23 |
| [LangChain](solutions/frameworks/langchain/) | `candidate` | SDK для сборки агентов из модели, инструментов и middleware поверх LangGraph. | agent-sdk, python, typescript, middleware | 1 | 0 | 2027-02-24 |
| [LangMem](solutions/frameworks/langmem/) | `candidate` | MIT-библиотека memory primitives для hot-path и background извлечения, поиска и консолидации памяти агентов. | agent-memory, long-term-memory, langgraph, memory-extraction, open-source | 1 | 0 | 2027-02-23 |
| [LiteLLM](solutions/frameworks/litellm/) | `candidate` | SDK и self-hosted AI Gateway для единого доступа к моделям, маршрутизации и учёта расходов. | llm-gateway, model-routing, cost-tracking, mcp, a2a, aipdlc | 1 | 0 | 2027-02-23 |
| [LlamaIndex](solutions/frameworks/llamaindex/) | `candidate` | Фреймворк для индексации данных, retrieval, RAG и агентов с пошаговыми workflows. | rag, retrieval, workflows, agent-sdk | 1 | 0 | 2027-02-24 |
| [Mem0](solutions/frameworks/mem0/) | `candidate` | Слой долговременной памяти агентов с извлечением фактов, поиском, library/self-hosted server и managed Platform. | agent-memory, long-term-memory, personalization, rag, self-hosted | 1 | 0 | 2027-02-23 |
| [Model Context Protocol](solutions/frameworks/model-context-protocol/) | `candidate` | Открытый стандарт подключения агентов к внешним инструментам, данным и рабочим процессам. | mcp, protocol, tools, context, integration, aipdlc | 1 | 0 | 2027-02-23 |
| [OpenAI Agents SDK](solutions/frameworks/openai-agents-sdk/) | `candidate` | SDK для циклов агентов, инструментов, передачи задач между агентами и трассировки. | agent-sdk, handoffs, guardrails, tracing | 1 | 0 | 2027-02-24 |
| [OpenRouter](solutions/frameworks/openrouter/) | `candidate` | Managed model gateway с единым API, каталогом моделей, fallbacks и политиками маршрутизации. | llm-gateway, model-routing, openai-compatible, fallbacks, managed | 1 | 0 | 2027-02-23 |
| [OpenTelemetry](solutions/frameworks/opentelemetry/) | `candidate` | Vendor-neutral стандарт, SDK и Collector для генерации и экспорта телеметрии агентной платформы. | observability, telemetry, traces, metrics, logs, aipdlc | 1 | 0 | 2027-02-23 |
| [Pydantic AI](solutions/frameworks/pydantic-ai/) | `candidate` | Python-фреймворк агентов с типизированными результатами, зависимостями и инструментами. | agent-sdk, python, structured-output, type-safety | 1 | 0 | 2027-02-24 |

## agents

| Решение | Статус | Описание | Теги | ADR | Применений | Пересмотр |
|---------|--------|----------|------|-----|------------|-----------|
| [Aider](solutions/agents/aider/) | `candidate` | Открытый терминальный coding-agent с Git-интеграцией и поддержкой облачных и локальных моделей. | coding-agent, cli, open-source, local-llm, git, aipdlc | 1 | 0 | 2027-02-23 |
| [Claude BugHunter](solutions/agents/claude-bughunter/) | `candidate` | Набор скиллов Claude Code для bug bounty и внешнего red teaming, включая разбор находок и подготовку отчётов. | agent-skills, claude-code, appsec, bug-bounty, red-team, reporting | 1 | 0 | 2027-02-24 |
| [Claude Code](solutions/agents/claude-code/) | `candidate` | Агентный coding-инструмент с инженерным циклом, инструментами, hooks, MCP и несколькими поверхностями запуска. | coding-agent, cli, agent-harness, mcp, hooks, aipdlc | 1 | 0 | 2027-02-23 |
| [Codex CLI](solutions/agents/codex-cli/) | `candidate` | Открытый локальный coding-agent OpenAI с CLI, IDE и desktop-поверхностями, sandbox и облачными моделями. | coding-agent, cli, agent-harness, sandbox, open-source | 1 | 0 | 2027-02-23 |
| [Devin](solutions/agents/devin/) | `candidate` | Коммерческий coding-агент Cognition с облачными сессиями, браузерными проверками и подготовкой PR. | coding-agent, asdlc, cloud, sandbox, pull-request, browser-testing | 1 | 0 | 2027-02-24 |
| [goose](solutions/agents/goose/) | `candidate` | Открытый локальный агент и переиспользуемый runtime с MCP/ACP, выбором моделей и desktop/CLI-поверхностями. | agent-harness, coding-agent, mcp, acp, local-llm, open-source | 1 | 0 | 2027-02-23 |
| [Jira Coding Agent](solutions/agents/jira-coding-agent/) | `candidate` | Готовит изменение кода по задаче Jira Cloud в песочнице с возможностью открыть PR. | coding-agent, sandbox | 1 | 0 | 2027-03-02 |
| [Letta](solutions/agents/letta/) | `candidate` | Открытый stateful agent runtime с долговременной памятью, CLI/App Server, каналами и managed Cloud. | agent-memory, stateful-agent, agent-harness, self-hosted, open-source | 1 | 0 | 2027-02-23 |
| [mini-SWE-agent](solutions/agents/mini-swe-agent/) | `candidate` | Минимальный Python-агент для задач в репозитории и воспроизводимых испытаний моделей. | coding-agent, cli, open-source, sandbox, evals, local-llm | 1 | 0 | 2027-02-24 |
| [Open SWE](solutions/agents/open-swe/) | `candidate` | Асинхронный агент LangChain для работы с задачами и PR. Текущая ветка проекта называется Robin. | coding-agent, asdlc, open-source, sandbox, pull-request, langgraph | 1 | 0 | 2027-02-24 |
| [OpenCode](solutions/agents/opencode/) | `candidate` | Открытый coding-agent с CLI и desktop-приложением, субагентами, разрешениями и выбором model provider. | coding-agent, cli, agent-harness, mcp, open-source | 1 | 0 | 2027-02-23 |
| [OpenHands](solutions/agents/openhands/) | `candidate` | Платформа coding-агентов с открытыми Agent Canvas и SDK, локальными моделями и Docker-исполнением. | coding-agent, self-hosted, sandbox, local-llm, agent-sdk, acp, open-source, aipdlc | 1 | 0 | 2027-02-23 |
| [Replicas](solutions/agents/replicas/) | `candidate` | Коммерческая платформа для фонового запуска выбранных coding-агентов в отдельных VM и доставки PR. | coding-agent, orchestration, asdlc, cloud, sandbox, pull-request | 1 | 0 | 2027-02-24 |

## orchestration

| Решение | Статус | Описание | Теги | ADR | Применений | Пересмотр |
|---------|--------|----------|------|-----|------------|-----------|
| [Amazon Bedrock AgentCore](solutions/orchestration/bedrock-agentcore/) | `candidate` | Модульная инфраструктура AWS для запуска агентов, управления инструментами и изолированного исполнения. | agent-runtime, aws, mcp, sandbox, governance | 1 | 0 | 2027-02-24 |
| [CrewAI](solutions/orchestration/crewai/) | `candidate` | Python framework для role-based Crews и event-driven Flows с tools, memory, checkpointing и MCP/A2A. | multi-agent, workflows, crews, flows, human-in-the-loop, open-source | 1 | 0 | 2027-02-23 |
| [Dify](solutions/orchestration/dify/) | `candidate` | Визуальная платформа для сборки и публикации LLM-приложений, агентов и RAG-процессов. | no-code, agent-builder, rag, workflows | 1 | 0 | 2027-02-24 |
| [Friday Code](solutions/orchestration/friday-code/) | `candidate` | Локальное приложение для координации coding-агентов и проверки изменений в отдельных Git worktree. | coding-agents, multi-agent, git-worktrees, desktop, mcp | 1 | 0 | 2027-03-02 |
| [Google Cloud Agent Runtime](solutions/orchestration/google-agent-runtime/) | `candidate` | Управляемый runtime Gemini Enterprise Agent Platform для развёртывания и масштабирования агентов. | agent-runtime, google-cloud, deployment, scaling | 1 | 0 | 2027-02-24 |
| [Jira Cloud](solutions/orchestration/jira-cloud/) | `candidate` | Координирует работу людей и агентов через задачи Jira и историю сессий. | agent-orchestration, asdlc | 1 | 0 | 2027-03-02 |
| [Langflow](solutions/orchestration/langflow/) | `candidate` | Визуальная среда сборки и запуска AI-процессов с компонентами и собственными расширениями. | low-code, visual-builder, rag, workflows | 1 | 0 | 2027-02-24 |
| [LangGraph](solutions/orchestration/langgraph/) | `candidate` | Низкоуровневый runtime stateful agent graphs с persistence, streaming, human-in-the-loop и явным control flow. | agent-orchestration, state-graph, durable-execution, human-in-the-loop, open-source | 1 | 0 | 2027-02-23 |
| [LangSmith Agent Server](solutions/orchestration/langsmith-agent-server/) | `candidate` | Runtime развёртывания агентов с API для потоков и запусков, persistence и streaming. | agent-runtime, deployment, persistence, streaming | 1 | 0 | 2027-02-24 |
| [LangSmith Fleet](solutions/orchestration/langsmith-fleet/) | `candidate` | Конструктор и среда запуска агентов без кода с шаблонами, подключениями и расписаниями. | no-code, agent-builder, automation, managed | 1 | 0 | 2027-02-24 |
| [Managed Deep Agents](solutions/orchestration/managed-deep-agents/) | `candidate` | Управляемый Deep Agents harness с инструментами, памятью, каналами и расписаниями. | agent-harness, managed, langsmith, sandbox | 1 | 0 | 2027-02-24 |
| [Microsoft Agent Framework](solutions/orchestration/microsoft-agent-framework/) | `candidate` | Открытый framework для agents и graph workflows на Python/.NET/Go с middleware, sessions и observability. | agent-framework, multi-agent, workflows, dotnet, python, opentelemetry | 1 | 0 | 2027-02-23 |
| [Microsoft Copilot Studio](solutions/orchestration/copilot-studio/) | `candidate` | Среда Power Platform для low-code разработки, публикации и интеграции агентов. | no-code, agent-builder, power-platform, automation | 1 | 0 | 2027-02-24 |
| [Microsoft Foundry Agent Service](solutions/orchestration/foundry-agent-service/) | `candidate` | Управляемая служба Microsoft для декларативных и размещаемых агентов и общих наборов инструментов. | agent-runtime, microsoft-foundry, deployment, mcp | 1 | 0 | 2027-02-24 |
| [n8n](solutions/orchestration/n8n/) | `candidate` | Fair-code платформа визальных workflows и интеграций с self-hosted Community и коммерческими редакциями. | workflow-automation, integrations, business-processes, self-hosted, fair-code | 1 | 0 | 2027-02-23 |
| [Obvious](solutions/orchestration/obvious/) | `candidate` | Облачная платформа для совместной работы агентов с задачами и артефактами; AutoBuild готовит изменения кода и PR. | multi-agent, workflows, coding-agent, asdlc, cloud, human-in-the-loop | 1 | 0 | 2027-03-01 |
| [OpenClaw Enterprise](solutions/orchestration/openclaw-enterprise/) | `candidate` | Открытый multi-tenant control plane для развёртывания и управления агентами в собственном контуре. | agent-control-plane, multi-tenant, governance, kubernetes, open-source, aipdlc | 1 | 0 | 2027-02-23 |
| [Temporal](solutions/orchestration/temporal/) | `candidate` | Зрелая durable execution platform для восстанавливаемых workflows, retries и долгих процессов вокруг агентов. | durable-execution, workflows, retries, recovery, agent-orchestration | 1 | 0 | 2027-02-23 |

## asdlc

| Решение | Статус | Описание | Теги | ADR | Применений | Пересмотр |
|---------|--------|----------|------|-----|------------|-----------|
| [agent-eval-loop](solutions/asdlc/agent-eval-loop/) | `candidate` | Набор навыков для построения оценок агентов по коду и трассам и последующего улучшения по результатам. | agent-evals, coding-evals, skills, regression-testing, open-source | 1 | 0 | 2027-03-02 |
| [BMad Method](solutions/asdlc/bmad-method/) | `candidate` | Открытая agile AiDD-методика с адаптируемой глубиной планирования, специализированными ролями и delivery workflows. | aidd, agile, planning, architecture, agent-skills, delivery-workflow | 1 | 0 | 2027-02-23 |
| [CodeRabbit](solutions/asdlc/coderabbit/) | `candidate` | Коммерческая платформа AI code review с PR triage, проверками, security scanning и Enterprise self-hosting. | ai-code-review, pull-requests, security-review, testing, git-platform | 1 | 0 | 2027-02-23 |
| [DeepWiki](solutions/asdlc/deepwiki/) | `candidate` | Облачная вики Cognition по GitHub-репозиториям с диаграммами, вопросами к коду и MCP. | codebase, documentation, wiki, mcp, hosted | 1 | 0 | 2027-02-24 |
| [DeepWiki-Open](solutions/asdlc/deepwiki-open/) | `candidate` | Самостоятельно разворачиваемый генератор вики для Git-репозиториев с диаграммами и вопросами к коду. | codebase, documentation, wiki, retrieval | 1 | 0 | 2027-02-24 |
| [DX](solutions/asdlc/atlassian-dx/) | `candidate` | Платформа аналитики разработки для оценки использования AI и динамики показателей поставки. | developer-experience, metrics | 1 | 0 | 2027-03-02 |
| [Inspect AI](solutions/asdlc/inspect-ai/) | `candidate` | Открытый Python evaluation framework с datasets, agents, tools, scorers, sandboxes и готовыми benchmarks. | llm-evals, agent-evals, sandbox, coding-evals, open-source | 1 | 0 | 2027-02-23 |
| [LangSmith Engine](solutions/asdlc/langsmith-engine/) | `candidate` | Агент анализа трасс, который группирует проблемы и предлагает исправления и наборы проверок. | agent-improvement, trace-analysis, evals, pull-request | 1 | 0 | 2027-02-24 |
| [LangSmith Evaluation](solutions/asdlc/langsmith-evaluation/) | `candidate` | Наборы данных, оценщики и эксперименты для сравнения версий агента и анализа рабочих запусков. | evals, datasets, regression, prompts | 1 | 0 | 2027-02-24 |
| [OpenSpec](solutions/asdlc/openspec/) | `candidate` | Лёгкий iterative spec framework для proposal, specs, design, tasks, implementation и архивирования изменений. | spec-driven-development, brownfield, change-management, agent-skills, open-source | 1 | 0 | 2027-02-23 |
| [OpenWiki](solutions/asdlc/openwiki/) | `candidate` | CLI LangChain для генерации и обновления Markdown-вики, которую используют coding-агенты. | codebase, documentation, deepagents, knowledge-base | 1 | 0 | 2027-02-24 |
| [PM Skills Marketplace](solutions/asdlc/pm-skills/) | `candidate` | Набор навыков и цепочек команд для продуктовых исследований, стратегии, спецификаций и запуска. | product-management, agent-skills, discovery, prd, planning | 1 | 0 | 2027-03-03 |
| [promptfoo](solutions/asdlc/promptfoo/) | `candidate` | MIT CLI и library для evals и red teaming prompts, RAG и agents с assertions и CI/CD-интеграцией. | llm-evals, agent-evals, red-teaming, ci-cd, rag, open-source | 1 | 0 | 2027-02-23 |
| [Spec Kit](solutions/asdlc/spec-kit/) | `candidate` | Открытый toolkit для spec-driven development, bug fixing и idea assessment с процессами, gates и agent integrations. | spec-driven-development, planning, coding-agent, workflows, quality-gates | 1 | 0 | 2027-02-23 |

## practices

| Решение | Статус | Описание | Теги | ADR | Применений | Пересмотр |
|---------|--------|----------|------|-----|------------|-----------|
| [CAFE(S)](solutions/practices/cafes/) | `candidate` | Методика диагностики качества контекста AI-агентов по пяти свойствам. | context-engineering, agent-evals, context-review | 1 | 0 | 2027-03-02 |
| [Длинный цикл работы агента](solutions/practices/long-horizon-agent-loop/) | `candidate` | Архитектура агента с прямыми вызовами инструментов, управлением контекстом и независимыми ветками работы. | agent-orchestration, context-engineering, tool-use, observability | 1 | 0 | 2027-03-02 |
