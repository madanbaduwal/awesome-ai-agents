# Tools

A **tool** is a single capability an agent can call: a function with a JSON schema, a provider's built-in tool, or a tool exposed by an MCP server. Connectors to *your apps and data* are in [connectors/](../connectors/).

[← Back to ecosystem](../README.md)

## 🟢 Open source

### Code execution & sandboxes
| Name | Status | What it does | Link |
| --- | --- | --- | --- |
| E2B | 🟢 | Secure cloud sandboxes for agent-run code (open SDK + infra; hosted cloud is paid) | [e2b-dev/E2B](https://github.com/e2b-dev/E2B) |
| Daytona | 🟢 | Sandboxed dev environments for running AI-generated code | [daytonaio/daytona](https://github.com/daytonaio/daytona) |
| Open Interpreter | 🟢 | Lets a model run code on your machine | [openinterpreter/open-interpreter](https://github.com/openinterpreter/open-interpreter) |

### Browser & computer use
| Name | Status | What it does | Link |
| --- | --- | --- | --- |
| Browser Use | 🟢 | Makes websites usable by agents | [browser-use/browser-use](https://github.com/browser-use/browser-use) |
| Playwright MCP | 🟢 | Browser automation as an MCP server | [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp) |
| Stagehand | 🟢 | AI browser automation framework | [browserbase/stagehand](https://github.com/browserbase/stagehand) |

### Web search, crawling & documents
| Name | Status | What it does | Link |
| --- | --- | --- | --- |
| Crawl4AI | 🟢 | LLM-friendly web crawler | [unclecode/crawl4ai](https://github.com/unclecode/crawl4ai) |
| SearXNG | 🟢 | Self-hosted metasearch, common agent search backend | [searxng/searxng](https://github.com/searxng/searxng) |
| Docling | 🟢 | Converts PDFs/Office docs into agent-ready text | [docling-project/docling](https://github.com/docling-project/docling) |
| MarkItDown | 🟢 | Converts files to Markdown for LLMs | [microsoft/markitdown](https://github.com/microsoft/markitdown) |

### Framework tool libraries
| Name | Status | What it does | Link |
| --- | --- | --- | --- |
| LangChain integrations | 🟢 | Hundreds of tool wrappers | [langchain-ai/langchain](https://github.com/langchain-ai/langchain) |
| LlamaHub | 🟢 | LlamaIndex tools and data loaders | [llamahub.ai](https://llamahub.ai) |
| CrewAI Tools | 🟢 | Tool kit for CrewAI agents | [crewAIInc/crewAI-tools](https://github.com/crewAIInc/crewAI-tools) |
| smolagents | 🟢 | Hugging Face agent library with tool hub | [huggingface/smolagents](https://github.com/huggingface/smolagents) |

## 🟡 Open core / source-available
| Name | Status | What it does | Link |
| --- | --- | --- | --- |
| Firecrawl | 🟡 | Turns sites into LLM-ready data (AGPL core + hosted API) | [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) |
| Composio | 🟡 | Open SDK; hosted tool catalog with managed auth | [ComposioHQ/composio](https://github.com/ComposioHQ/composio) |

## 🔴 Closed source
| Name | Status | What it does | Link |
| --- | --- | --- | --- |
| OpenAI built-in tools | 🔴 | Web search, file search, code interpreter, computer use in the Responses API | [platform.openai.com/docs](https://platform.openai.com/docs) |
| Anthropic API tools | 🔴 | Web search, web fetch, code execution, computer use, bash, text editor | [docs.claude.com](https://docs.claude.com) |
| Gemini API tools | 🔴 | Grounding with Google Search, code execution, URL context | [ai.google.dev](https://ai.google.dev) |
| Tavily | 🔴 | Search API built for agents | [tavily.com](https://tavily.com) |
| Exa | 🔴 | Neural web search API | [exa.ai](https://exa.ai) |
| Perplexity Sonar API | 🔴 | Search-grounded answers API | [docs.perplexity.ai](https://docs.perplexity.ai) |
| Brave Search API | 🔴 | Independent web index API | [brave.com/search/api](https://brave.com/search/api) |
| Browserbase | 🔴 | Hosted headless browsers for agents | [browserbase.com](https://browserbase.com) |

## My tools

<!-- Add tools you build or use here -->
