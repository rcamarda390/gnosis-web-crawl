---
title: "gnosis-mcp readme: AI-Friendly Docs"
category: general
audience: agent
tags: ["gnosis-mcp"]
source_url: https://pypi.org/project/gnosis-mcp/
last_reviewed: 2026-10-06
verified_against: "gnosis-mcp 0.17.5"
task: "Use gnosis-mcp readme: AI-Friendly Docs."
relates_to: ["gnosis-mcp-readme", "gnosis-mcp-readme-5"]
---

# gnosis-mcp readme

> Source: https://pypi.org/project/gnosis-mcp/ · Verified against: gnosis-mcp 0.17.5 · Last reviewed: 2026-10-06 · Task: Use gnosis-mcp readme: AI-Friendly Docs.

## AI-Friendly Docs

| File                                                                                        | Purpose                                      |
| ------------------------------------------------------------------------------------------- | -------------------------------------------- |
| [`llms.txt`](https://github.com/nicholasglazer/gnosis-mcp/blob/main/llms.txt)               | Quick overview — what it does, tools, config |
| [`llms-full.txt`](https://github.com/nicholasglazer/gnosis-mcp/blob/main/llms-full.txt)     | Complete reference in one file               |
| [`llms-install.md`](https://github.com/nicholasglazer/gnosis-mcp/blob/main/llms-install.md) | Step-by-step installation guide              |

## Development

```bash
git clone https://github.com/nicholasglazer/gnosis-mcp.git
cd gnosis-mcp
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest                    # 862 tests, no database needed
ruff check src/ tests/
```

All tests run without a database. Keep it that way.

Good first contributions: new embedding providers, export formats, ingestion for new file types (via optional extras). Open an issue first for larger changes.

## Sponsors

If Gnosis MCP saves you time, consider [sponsoring the project](https://github.com/sponsors/nicholasglazer).

## License

[MIT](https://github.com/nicholasglazer/gnosis-mcp/blob/main/LICENSE)

## Learn more

- [Documentation index](https://github.com/nicholasglazer/gnosis-mcp/blob/main/docs/overview.md) — the canonical map of every docs page
- [Installation guide](https://github.com/nicholasglazer/gnosis-mcp/blob/main/llms-install.md) — copy-paste setup for every MCP client
- [Published docs](https://gnosismcp.com/doc/) — the same docs, rendered for browsing
- [PyPI](https://pypi.org/project/gnosis-mcp/) — releases, version history, install
- [Why this exists](https://teru.sh/blog/gnosis-mcp-docs-in-60ms/) — the write-up behind gnosis-mcp
