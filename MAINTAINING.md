# Maintaining this repo

A collection repo: Markdown files plus the images they use. There's nothing to build or run.

## Layout

```text
.
├── README.md                 ← intro + the agent list from e2b-dev/awesome-ai-agents
├── agent-ecosystem/          ← skills, tools, plugins, connectors (open vs closed source)
│   ├── skills/  tools/  plugins/  connectors/
│   └── _TEMPLATE.md
├── my-collections/           ← my own guides and lists
│   └── content-creation/Content-creations.md
├── assets/                   ← all images (upstream images + downloaded copies in external/)
│   └── ecosystem/            ← screenshots for agent-ecosystem/
├── UPSTREAM_CHANGES.md       ← my notes on what changed upstream
└── LICENSE.md
```

## Adding things

| I want to… | Do this |
| --- | --- |
| Add a tool / skill / plugin / connector | Add a row in `agent-ecosystem/<category>/README.md` (see `_TEMPLATE.md`) |
| Add my own guide | Create `my-collections/<topic>/…` and list it in `my-collections/README.md` |
| Add an image | Save it in `assets/` (or `assets/ecosystem/`) and link it with a relative path |

## Keeping up with the original list

1. On GitHub, open [e2b-dev/awesome-ai-agents](https://github.com/e2b-dev/awesome-ai-agents) → **Watch** → **Custom** → tick what you want notified about (or check its [commits page](https://github.com/e2b-dev/awesome-ai-agents/commits/main) now and then).
2. When something new is added there, copy the new entry into `README.md` in the same place.
3. If the entry has an image, save it into `assets/external/` and point the link at it.
4. Add a line to `UPSTREAM_CHANGES.md` so you remember what you pulled in.

Keep your own additions in `agent-ecosystem/` and `my-collections/` rather than inside the upstream part of `README.md`, so copying upstream changes stays simple.
