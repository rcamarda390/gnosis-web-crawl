---
title: "Proxy Server: Compression tuning"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Proxy Server: Compression tuning."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-7.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-9.md
---

# Proxy Server

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Proxy Server: Compression tuning.

## Compression tuning

Fine-grained control over what gets compressed and how hard. Most users pick a profile instead and never touch these.

| Flag / env | Default | Effect |
|---|---|---|
| --mode / HEADROOM_MODE | cache | cache compresses only the newest delta (prefix-cache safe); token maximizes removal. |
| --target-ratio / HEADROOM_TARGET_RATIO | unset | Keep-ratio for ML text compression; lower = more aggressive (e.g. 0.10). |
| HEADROOM_MIN_TOKENS | 500 | Minimum block size before a tool output is compressed. |
| HEADROOM_SHELL_RESULT_MIN_CHARS | 2000 | Shell tool results shorter than this many characters bypass lossy compression. For top-level text blocks, the threshold uses their combined text length. Byte-lossless folds such as search grouping may still apply. Applies to bash, shell, local_shell, and aliases such as run_shell_command/execute_command; set 0 to restore lossy compression. |
| HEADROOM_COMPRESS_USER_MESSAGES | profile | Compress text inside user-role messages. The coding profile turns this on; set 0 to keep user text verbatim under it. Anthropic tool_result blocks compress either way. No --compress-user-messages flag on headroom proxy; the direct module entry point (python -m headroom.proxy.server) does accept one. |
| HEADROOM_COMPRESS_SYSTEM_MESSAGES | unset | Compress system prompts. Off by default to keep the hottest cache prefix stable. |
| HEADROOM_PROTECT_RECENT | profile | Never compress the N most recent turns. |
| --protect-tool-results / HEADROOM_PROTECT_TOOL_RESULTS | empty | Comma-separated tool names whose output is never lossy-compressed. |
| --compressor (repeatable) / HEADROOM_COMPRESSORS | all | Restrict to specific compressors: smart_crusher,kompress,code_aware,search,log,tabular,config,html,image. Leaving out image also turns off the proxy's image stage. |
| --code-aware / --no-code-aware | off | AST-based [code compression](https://github.com/docs/code-compression). Requires headroom-ai[code]. |

## Kompress (ML compression)

Kompress is the ModernBERT/ONNX compressor that ContentRouter falls back to for prose and unstructured text. It can run in-process or be offloaded to a hosted endpoint.

| Flag / env | Default | Effect |
|---|---|---|
| --disable-kompress / HEADROOM_DISABLE_KOMPRESS | false | Turn off ML compression; keep the structural compressors. |
| --disable-kompress-anthropic / --disable-kompress-openai | inherit | Per-provider override. |
| HEADROOM_FORCE_KOMPRESS_ALL | false | Route *all* content through Kompress, bypassing per-type selection. No --force-kompress-all flag on headroom proxy; the direct module entry point (python -m headroom.proxy.server) does accept one. |
| HEADROOM_KOMPRESS_ENDPOINT | none | Offload ML compression to a remote /compress endpoint (e.g. a Modal deployment) instead of running the model locally. |
| HEADROOM_KOMPRESS_ENDPOINT_TOKEN | none | Bearer token for the remote endpoint. |
| HEADROOM_KOMPRESS_BACKEND | auto | Compute backend: auto, onnx_cpu, onnx_coreml, pytorch, pytorch_mps. |
