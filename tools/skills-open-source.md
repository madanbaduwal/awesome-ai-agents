# Skills — Open Source

A **skill** is a folder with a `SKILL.md` file (YAML front matter: `name`, `description`) plus optional `scripts/`, `references/`, and `assets/`. The agent reads only the name and description up front and loads the full skill when a task matches, so many skills can be installed without filling the context window. The format is the open [Agent Skills](https://agentskills.io) standard, so one skill works across Claude, Codex, Copilot, Cursor, Gemini CLI, goose and others.

**Legend:** 🟢 Open source · 🟡 Open core / source-available (open code or SDK, paid hosted platform)

See also: [Skills — Closed Source](skills-closed-source.md)

## 🟢 Open source — skill collections & tooling

| Name | Status | What it does | Works with | Link |
| --- | --- | --- | --- | --- |
| Agent Skills spec | 🟢 | The specification and reference SDK | Any agent | [agentskills/agentskills](https://github.com/agentskills/agentskills) |
| Anthropic skills | 🟢 | Official example skills (document creation, design, testing, MCP builder …) | Claude, any Agent Skills client | [anthropics/skills](https://github.com/anthropics/skills) |
| OpenAI skills | 🟢 | Curated skills catalog for Codex | Codex, any Agent Skills client | [openai/skills](https://github.com/openai/skills) |
| Superpowers | 🟢 | Engineering workflow skills: brainstorm → plan → TDD → review | Claude Code, Codex, others | [obra/superpowers](https://github.com/obra/superpowers) |
| Agent Skills (Addy Osmani) | 🟢 | Production-grade engineering skills | Coding agents | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) |
| Awesome Claude Skills | 🟢 | Community list of skills | Claude | [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) |
| Awesome Codex Skills | 🟢 | Community list of Codex skills | Codex | [ComposioHQ/awesome-codex-skills](https://github.com/ComposioHQ/awesome-codex-skills) |
| skills CLI | 🟢 | `npx skills add owner/repo` installer across agents | Many agents | [vercel-labs/skills](https://github.com/vercel-labs/skills) |

## My skills

<!-- Add open-source skills you use here -->
