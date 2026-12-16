# Connectors — Open Source

A **connector** links an agent to an outside app or data source — Gmail, GitHub, Slack, Notion, a database — usually with per-user authentication. Today almost every connector is an **MCP server**; ChatGPT now calls connectors "apps", and Claude calls them "connectors". Integration platforms host hundreds of connectors behind one MCP endpoint and handle OAuth for you.

**Legend:** 🟢 Open source · 🟡 Open core / source-available (open code or SDK, paid hosted platform)

See also: [Connectors — Closed Source](connectors-closed-source.md)

## Protocols and standards (the open specs connectors build on)

| Name | Status | What it standardizes | Link |
| --- | --- | --- | --- |
| Model Context Protocol (MCP) | 🟢 | How agents connect to tools and data (servers expose tools, resources, prompts) | [modelcontextprotocol.io](https://modelcontextprotocol.io) |
| MCP Registry | 🟢 | Official open catalog + API of public MCP servers | [registry.modelcontextprotocol.io](https://registry.modelcontextprotocol.io) |
| Agent Skills (`SKILL.md`) | 🟢 | Portable skill folders that work across agent apps | [agentskills.io](https://agentskills.io) |
| Agent2Agent (A2A) | 🟢 | How agents from different vendors talk to each other | [a2a-protocol.org](https://a2a-protocol.org) |
| AGENTS.md | 🟢 | A README for coding agents: project instructions in one file | [agents.md](https://agents.md) |
| MCP Apps / OpenAI Apps SDK | 🟢 | Interactive UI returned by MCP tools inside chat apps | [developers.openai.com/apps-sdk](https://developers.openai.com/apps-sdk) |

MCP, Agent Skills, AGENTS.md, goose and A2A are all stewarded by the **Agentic AI Foundation (AAIF)** under the Linux Foundation.

## 🟢 Open source — MCP servers & registries

| Name | Status | What it does | Link |
| --- | --- | --- | --- |
| MCP Registry | 🟢 | Official open catalog + API of public MCP servers | [modelcontextprotocol/registry](https://github.com/modelcontextprotocol/registry) |
| MCP reference servers | 🟢 | Reference servers (filesystem, git, fetch, memory …) | [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) |
| MCP SDKs | 🟢 | Official SDKs (TypeScript, Python, Go, Java, C#, Ruby …) | [github.com/modelcontextprotocol](https://github.com/modelcontextprotocol) |
| GitHub MCP Server | 🟢 | Repos, issues, PRs, Actions | [github/github-mcp-server](https://github.com/github/github-mcp-server) |
| Playwright MCP | 🟢 | Browser control | [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp) |
| Klavis AI | 🟢 | Open-source hosted MCP servers with built-in OAuth | [Klavis-AI/klavis](https://github.com/Klavis-AI/klavis) |
| Activepieces | 🟢 | Automation platform exposing pieces as MCP servers (MIT core) | [activepieces/activepieces](https://github.com/activepieces/activepieces) |
| A2A SDKs | 🟢 | Agent-to-agent connections across vendors | [a2aproject](https://github.com/a2aproject) |
| awesome-mcp-servers | 🟢 | Large community list of MCP servers | [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) |

## 🟡 Open core / source-available

| Name | Status | What it does | Link |
| --- | --- | --- | --- |
| Composio | 🟡 | 500+ app integrations behind one MCP endpoint, managed OAuth | [composio.dev](https://composio.dev) |
| Arcade | 🟡 | Per-user authorized tool runtime / MCP gateway (`arcade-mcp` is open) | [ArcadeAI/arcade-mcp](https://github.com/ArcadeAI/arcade-mcp) |
| Nango | 🟡 | Auth + integrations for 1,600+ APIs, MCP server (source-available) | [NangoHQ/nango](https://github.com/NangoHQ/nango) |
| n8n | 🟡 | Workflow automation with MCP client/server nodes (fair-code license) | [n8n-io/n8n](https://github.com/n8n-io/n8n) |
| Pipedream Connect | 🟡 | Managed OAuth + remote MCP server with thousands of tools (open components, hosted platform) | [pipedream.com/connect](https://pipedream.com/connect) |
| Docker MCP Catalog & Toolkit | 🟡 | Containerized MCP servers and gateway | [docs.docker.com](https://docs.docker.com/ai/mcp-catalog-and-toolkit/) |

## My connectors

<!-- Add open-source connectors you use here -->
