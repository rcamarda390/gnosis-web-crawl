---
title: "Installation: Extras (cont. 1)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/installation.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Installation: Extras (cont. 1)."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-installation.md
  - by-subject/headroom/docs/headroom-docs-content-docs-installation-3.md
---

# Installation

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/installation.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Installation: Extras (cont. 1).

## Extras (cont. 1)

| Extra | What it adds | Install command |
|---|---|---|
| proxy | Proxy server, HTTP API, MCP runtime, local ONNX Kompress path | pip install "headroom-ai[proxy]" |
| proxy-prod | proxy plus gunicorn on Unix production hosts | pip install "headroom-ai[proxy,proxy-prod]" |
| ml | PyTorch/Hugging Face Kompress backend and model tooling; opt-in, not in [all] | pip install "headroom-ai[ml]" |
| code | CodeCompressor (tree-sitter AST parsing) | pip install "headroom-ai[code]" |
| memory | Persistent memory (sqlite-vec, sentence-transformers); opt-in, not in [all] | pip install "headroom-ai[memory]" |
| vector | Optional HNSW vector backend (hnswlib) — needs a C++ toolchain; not in [all] | pip install "headroom-ai[vector]" |
| memory-stack | Optional Qdrant + Neo4j memory backend helpers; not in [all]. Headroom turns off Mem0's PostHog telemetry by default; set MEM0_TELEMETRY=True to allow it | pip install "headroom-ai[memory-stack]" |
| relevance | fastembed-based relevance scoring (BAAI/bge-small-en-v1.5, ONNX) | pip install "headroom-ai[relevance]" |
| image | Image compression (Pillow, ONNX runtime, OCR) | pip install "headroom-ai[image]" |
| reports | HTML/Markdown report generation (Jinja2) | pip install "headroom-ai[reports]" |
| otel | OpenTelemetry exporter (OTLP) | pip install "headroom-ai[otel]" |
| voice | Voice/audio support; opt-in, not in [all] | pip install "headroom-ai[voice]" |
| voice-train | Voice training dependencies; not in [all] | pip install "headroom-ai[voice-train]" |
| mcp | MCP server tools (headroom_compress, headroom_retrieve, headroom_stats) | pip install "headroom-ai[mcp]" |
| langchain | LangChain HeadroomChatModel wrapper; not in [all] | pip install "headroom-ai[langchain]" |
| agno | Agno HeadroomAgnoModel wrapper; not in [all] | pip install "headroom-ai[agno]" |
| strands | AWS Strands Agents integration; not in [all] | pip install "headroom-ai[strands]" |

## Extras (cont. 2)

| Extra | What it adds | Install command |
|---|---|---|
| *(none)* | CrewAI integration: no extra, install CrewAI alongside Headroom | pip install headroom-ai crewai |
| autogen | AutoGen AgentChat integration; not in [all] | pip install "headroom-ai[autogen]" |
| anyllm | any-llm multi-provider backend (Python 3.11+); not in [all] | pip install "headroom-ai[anyllm]" |
| bedrock | Native AWS Bedrock credentials/backend support; not in [all] | pip install "headroom-ai[bedrock]" |
| redis | Redis client for state shared across replicas (HEADROOM_CCR_BACKEND=redis, HEADROOM_COMPRESS_SESSION_STORE); not in [all], included in every Docker image | pip install "headroom-ai[redis]" |
| evals | Evaluation framework (GSM8K, SQuAD, BFCL benchmarks); opt-in, not in [all] | pip install "headroom-ai[evals]" |
| pytorch-mps | Apple-GPU (MPS) memory-embedder offload — macOS only, not in [all] (torch + sentence-transformers); opt in with HEADROOM_EMBEDDER_RUNTIME=pytorch_mps | pip install "headroom-ai[pytorch-mps]" |
| html | HTML main-content extraction with trafilatura | pip install "headroom-ai[html]" |
| spreadsheet | .xlsx / .xls ingestion with openpyxl and xlrd | pip install "headroom-ai[spreadsheet]" |
| lean | Torch-free proxy bundle for constrained environments (a dependency profile; it provides no isolation). sandbox is a deprecated alias | pip install "headroom-ai[lean]" |
| all | CLI/proxy feature set without PyTorch-backed dependencies | pip install "headroom-ai[all]" |

[all] is the built-in CLI/proxy feature set, not every integration or
PyTorch-backed feature. The rows marked “not in [all]” must be requested
explicitly. PyPI's Linux PyTorch wheels can include CUDA runtime packages.

You can combine extras:

```bash
pip install "headroom-ai[proxy,langchain,ml]"
```
