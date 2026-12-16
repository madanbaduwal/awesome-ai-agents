# Connectors (MCP servers & integration platforms)

A **connector** links an agent to an outside app or data source — Gmail, GitHub, Slack, Notion, a database — usually with per-user authentication. Today almost every connector is an **MCP server**; ChatGPT now calls connectors "apps", and Claude calls them "connectors". Integration platforms host hundreds of connectors behind one MCP endpoint and handle OAuth for you.

[← Back to ecosystem](../README.md)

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

## 🔴 Closed source

| Name | Status | What it does | Link |
| --- | --- | --- | --- |
| Zapier MCP | 🔴 | Exposes Zapier's app actions to any MCP client | [zapier.com/mcp](https://zapier.com/mcp) |
| Merge Agent Handler | 🔴 | Unified-API connectors for agents | [merge.dev](https://merge.dev) |
| Paragon ActionKit | 🔴 | Embedded integrations as agent tools | [useparagon.com](https://www.useparagon.com) |
| Scalekit AgentKit | 🔴 | Agent auth + virtual MCP server | [scalekit.com](https://www.scalekit.com) |
| Workato | 🔴 | Enterprise iPaaS with agent/MCP support | [workato.com](https://www.workato.com) |
| CData Connect AI | 🔴 | Governed access to enterprise data sources over MCP | [cdata.com](https://www.cdata.com) |
| Claude connectors directory | 🔴 | Remote MCP connectors in Claude apps | [claude.com/connectors](https://claude.com/connectors) |
| ChatGPT apps | 🔴 | Connectors/apps inside ChatGPT | [help.openai.com](https://help.openai.com/en/articles/11487775-apps-in-chatgpt) |
| Smithery | 🔴 | MCP server directory and hosting | [smithery.ai](https://smithery.ai) |

## My connectors

<!-- Add connectors you build or use here -->
