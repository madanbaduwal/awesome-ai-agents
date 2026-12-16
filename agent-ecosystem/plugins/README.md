# Plugins & Extensions

A **plugin** (called an *extension* in Gemini CLI and goose) is an installable bundle for one agent app. It usually packages skills, MCP servers, slash commands, sub-agents, and hooks behind a manifest such as `.claude-plugin/plugin.json` or `.codex-plugin/plugin.json`, and is installed from a **marketplace** (often just a Git repo with a `marketplace.json`). Claude Code, Codex, and Gemini CLI now use very similar plugin architectures, so many marketplaces publish for all three.

[← Back to ecosystem](../README.md)

## 🟢 Open source — plugin systems & marketplaces

| Name | Status | What it does | Install | Link |
| --- | --- | --- | --- | --- |
| Claude Code plugins (official marketplace) | 🟢 | Official Anthropic plugin catalog | `/plugin install <name>@claude-plugins-official` | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) |
| OpenAI Codex plugins | 🟢 | Plugins with skills, MCP servers, hooks for Codex CLI/app | `codex plugin install` | [openai/codex](https://github.com/openai/codex) |
| Gemini CLI extensions | 🟢 | MCP servers, commands, skills, themes for Gemini CLI | `gemini extensions install` | [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli) |
| goose extensions | 🟢 | MCP-based extensions for goose (AAIF project) | in-app | [block/goose](https://github.com/block/goose) |
| OpenCode plugins | 🟢 | npm/local plugins for OpenCode | npm | [opencode.ai](https://opencode.ai) |
| Cline MCP marketplace | 🟢 | One-click MCP servers in the Cline VS Code agent | in-app | [cline/cline](https://github.com/cline/cline) |
| Continue | 🟢 | Open-source IDE agent with configurable blocks/MCP | in-app | [continuedev/continue](https://github.com/continuedev/continue) |
| Dify plugins | 🟢 | Tools, models, and agent strategies for Dify | in-app | [langgenius/dify-plugins](https://github.com/langgenius/dify-plugins) |
| wshobson/agents | 🟢 | Multi-harness plugin marketplace (Claude Code, Codex, Cursor, OpenCode, Gemini CLI) | marketplace | [wshobson/agents](https://github.com/wshobson/agents) |
| Superpowers marketplace | 🟢 | Marketplace for the Superpowers skills | marketplace | [obra/superpowers-marketplace](https://github.com/obra/superpowers-marketplace) |
| awesome-ai-plugins | 🟢 | Cross-assistant plugin catalog | list | [hashgraph-online/awesome-ai-plugins](https://github.com/hashgraph-online/awesome-ai-plugins) |

## 🔴 Closed source — app plugin stores

| Name | Status | What it does | Link |
| --- | --- | --- | --- |
| ChatGPT apps directory | 🔴 | Apps (formerly plugins/connectors), built on MCP via the Apps SDK; shared with Codex | [chatgpt.com/apps](https://chatgpt.com/apps) |
| Claude apps (desktop / Cowork) | 🔴 | Plugins with skills, connectors, commands for Claude | [claude.com](https://claude.com) |
| Cursor | 🔴 | Plugins and MCP in the Cursor editor | [cursor.com](https://cursor.com) |
| GitHub Copilot extensions | 🔴 | Extensions and MCP for Copilot | [github.com/marketplace](https://github.com/marketplace) |
| Google Antigravity | 🔴 | Plugins for Google's agent IDE | [antigravity.google](https://antigravity.google) |
| Microsoft Copilot Studio | 🔴 | Plugins/actions for Microsoft 365 Copilot agents | [microsoft.com/copilot-studio](https://www.microsoft.com/microsoft-copilot/microsoft-copilot-studio) |

## My plugins

<!-- Add plugins you build or use here -->
