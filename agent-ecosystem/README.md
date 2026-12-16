# 🧩 Agent Ecosystem: Skills, Tools, Plugins & Connectors

Everything an AI agent *uses* — as opposed to the agents themselves (those are in the [main list](../README.md)).

**Legend:** 🟢 Open source · 🟡 Open core / source-available (open SDK or spec, hosted or paid platform) · 🔴 Closed source

Last reviewed: 2026-12-16

## How the pieces fit

| Building block | What it is | Typical format | Folder |
| --- | --- | --- | --- |
| **Skill** | Packaged know-how: instructions, scripts, and references an agent loads only when a task needs it | A folder with a `SKILL.md` ([Agent Skills standard](https://agentskills.io)) | [skills/](skills/) |
| **Tool** | One callable capability: search the web, run code, drive a browser, read a file | A function/JSON schema, built-in API tool, or an MCP tool | [tools/](tools/) |
| **Plugin / extension** | An installable bundle for a specific agent app: skills + MCP servers + commands + hooks | `plugin.json` + marketplace (Claude Code, Codex, Gemini CLI …) | [plugins/](plugins/) |
| **Connector** | A link to an external app or data source (Gmail, GitHub, Slack, a database), usually with auth | An MCP server, or an integration platform that hosts many | [connectors/](connectors/) |
| **Protocol** | The open standard underneath that makes the above portable | MCP, A2A, Agent Skills, AGENTS.md | [protocols](#protocols-and-standards) |

```text
Agent app (Claude Code, Codex, ChatGPT, goose …)
 ├── Plugin  ──► bundles Skills + Connectors + commands/hooks
 ├── Skill   ──► SKILL.md + scripts (loaded on demand)
 └── Tool call ──► built-in tool  or  Connector (MCP server) ──► external app/API
                                         └── Agent ⇄ Agent via A2A
```

## Protocols and standards

| Name | Status | What it standardizes | Link |
| --- | --- | --- | --- |
| Model Context Protocol (MCP) | 🟢 | How agents connect to tools and data (servers expose tools, resources, prompts) | [modelcontextprotocol.io](https://modelcontextprotocol.io) |
| MCP Registry | 🟢 | Official open catalog + API of public MCP servers | [registry.modelcontextprotocol.io](https://registry.modelcontextprotocol.io) |
| Agent Skills (`SKILL.md`) | 🟢 | Portable skill folders that work across agent apps | [agentskills.io](https://agentskills.io) |
| Agent2Agent (A2A) | 🟢 | How agents from different vendors talk to each other | [a2a-protocol.org](https://a2a-protocol.org) |
| AGENTS.md | 🟢 | A README for coding agents: project instructions in one file | [agents.md](https://agents.md) |
| MCP Apps / OpenAI Apps SDK | 🟢 | Interactive UI returned by MCP tools inside chat apps | [developers.openai.com/apps-sdk](https://developers.openai.com/apps-sdk) |

MCP, Agent Skills, AGENTS.md, goose and A2A are all stewarded by the **Agentic AI Foundation (AAIF)** under the Linux Foundation.

## Master list at a glance

### 🟢 Open source

| Category | Highlights |
| --- | --- |
| Skills | [anthropics/skills](https://github.com/anthropics/skills) · [openai/skills](https://github.com/openai/skills) · [obra/superpowers](https://github.com/obra/superpowers) · [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) · [vercel-labs/skills](https://github.com/vercel-labs/skills) |
| Tools | [E2B](https://github.com/e2b-dev/E2B) · [Browser Use](https://github.com/browser-use/browser-use) · [Playwright MCP](https://github.com/microsoft/playwright-mcp) · [Crawl4AI](https://github.com/unclecode/crawl4ai) · [Stagehand](https://github.com/browserbase/stagehand) · [Daytona](https://github.com/daytonaio/daytona) · [LangChain integrations](https://github.com/langchain-ai/langchain) · [LlamaHub](https://llamahub.ai) |
| Plugins | [Claude Code plugins](https://github.com/anthropics/claude-plugins-official) · [Codex plugins](https://github.com/openai/codex) · [Gemini CLI extensions](https://github.com/google-gemini/gemini-cli) · [goose extensions](https://github.com/block/goose) · [wshobson/agents](https://github.com/wshobson/agents) · [Dify plugins](https://github.com/langgenius/dify-plugins) |
| Connectors | [MCP reference servers](https://github.com/modelcontextprotocol/servers) · [GitHub MCP server](https://github.com/github/github-mcp-server) · [Klavis](https://github.com/Klavis-AI/klavis) · [Activepieces](https://github.com/activepieces/activepieces) · [awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) |

### 🟡 Open core / source-available

| Category | Highlights |
| --- | --- |
| Tools | [Firecrawl](https://github.com/firecrawl/firecrawl) · [Composio](https://github.com/ComposioHQ/composio) SDK |
| Connectors | [Nango](https://github.com/NangoHQ/nango) · [n8n](https://github.com/n8n-io/n8n) · [Arcade](https://github.com/ArcadeAI/arcade-mcp) · [Pipedream Connect](https://pipedream.com/connect) · [Docker MCP Toolkit](https://docs.docker.com/ai/mcp-catalog-and-toolkit/) |

### 🔴 Closed source

| Category | Highlights |
| --- | --- |
| Skills | Skills inside Claude apps, ChatGPT/Codex, GitHub Copilot (the *format* is open; the hosting apps are not) |
| Tools | OpenAI built-in tools · Anthropic API tools · Gemini API tools · Tavily · Exa · Perplexity Sonar · Brave Search API · Browserbase |
| Plugins | ChatGPT apps directory · Cursor · GitHub Copilot extensions · Google Antigravity · Claude desktop/Cowork plugins |
| Connectors | Zapier MCP · Merge Agent Handler · Paragon ActionKit · Scalekit AgentKit · Workato · CData Connect AI · Microsoft Copilot Studio connectors |

Full tables with descriptions are in each folder.

## Adding an entry

Copy a row in the relevant folder's table and keep the columns: **Name · Status · What it does · Works with · Link**. See [`_TEMPLATE.md`](_TEMPLATE.md).
