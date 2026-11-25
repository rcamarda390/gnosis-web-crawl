---
title: "Configuration: Environment Variables (cont. 1)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/configuration.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Configuration: Environment Variables (cont. 1)."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-configuration.md
  - by-subject/headroom/docs/headroom-docs-content-docs-configuration-5.md
  - by-subject/headroom/docs/headroom-docs-content-docs-configuration-7.md
---

# Configuration

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/configuration.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Configuration: Environment Variables (cont. 1).

## Environment Variables (cont. 1)

| Variable | Description | Default |
|----------|-------------|---------|
| HEADROOM_TOIN_PATH | Override TOIN telemetry file location. Always wins when set. | derived from ${HEADROOM_WORKSPACE_DIR} |
| HEADROOM_SUBSCRIPTION_STATE_PATH | Override subscription tracker state file. Always wins when set. | derived from ${HEADROOM_WORKSPACE_DIR} |
| HEADROOM_PERIODIC_TOIN_STATS | Controls periodic TOIN stats logging in long-lived proxy workers. Set to 0, false, off, or no to disable the 5-minute stats loop without disabling TOIN learning or request-time feedback. | true |
| HEADROOM_MEMORY_INJECTION_MODE | Memory-context routing mode: live_zone_tail (default), disabled, or tool (auto-injection off; the agent calls memory tools explicitly). The legacy system_prompt mode was retired by PR-A2; supplying it raises. | live_zone_tail |
| HEADROOM_PROXY_PYTHON_FORWARDER_MODE | Python forwarder serialization mode. byte_faithful (default) forwards original request bytes verbatim when no transform mutated the body and re-serializes canonically only when needed — keeps Anthropic prompt-cache hit-rate intact. legacy_json_kwarg is an explicit operator opt-in for emergency rollback to the historical httpx ... json=body behavior. NOT a fallback — only flip on explicit operator decision. | byte_faithful |
| HEADROOM_STRIP_INTERNAL_HEADERS | Python proxy: whether to strip internal x-headroom-* request headers (e.g. x-headroom-bypass, x-headroom-mode, x-headroom-user-id, x-headroom-stack, x-headroom-base-url) before every upstream forwarder call (PR-A5, fixes P5-49). enabled (default) stops fingerprinting / leakage. disabled is an explicit operator opt-in for diagnostic shadow tracing — NOT a fallback. Inbound reads of these headers (bypass gating, memory user-id resolution) are unaffected because they read request.headers directly. | enabled |

## Environment Variables (cont. 2)

| Variable | Description | Default |
|----------|-------------|---------|
| HEADROOM_PROXY_STRIP_INTERNAL_HEADERS | Rust proxy: same policy as HEADROOM_STRIP_INTERNAL_HEADERS but for the Rust transparent proxy. Stripping happens inside build_forward_request_headers so both HTTP and WebSocket upstream calls are gated by one flag. enabled default; disabled operator opt-in for diagnostic shadow tracing. Response-side X-Headroom-* injection (e.g. x-headroom-tokens-saved) is unrelated and stays. | enabled |
| HEADROOM_EMBEDDER_RUNTIME | Set to pytorch_mps to run the memory embedder via the torch sentence-transformers backend on the Apple GPU (MPS). Only engages when Apple MPS is actually available; otherwise it logs a warning and uses the existing default embedder selection path. pytorch_mps is the only accepted value. Requires the [pytorch-mps] extra. See [Memory](https://github.com/docs/memory#embedding-runtime--gpu-offload-apple-silicon). | default embedder selection |
| HEADROOM_KOMPRESS_BACKEND | Selects the Kompress (ModernBERT) inference backend, separate from HEADROOM_EMBEDDER_RUNTIME above. auto tries ONNX CPU then falls back to PyTorch; onnx/onnx_cpu and onnx_coreml force ONNX Runtime (CPU or CoreML); pytorch and pytorch_mps force PyTorch (pytorch_mps targets Apple's GPU, with mps/torch_mps accepted as aliases). | auto |
| ORT_DYLIB_PATH | Path to the ONNX Runtime shared library loaded by the Rust core (magika detection, fastembed embeddings), which loads ORT dynamically on every platform. Auto-pinned at import headroom to the library inside the onnxruntime pip package (onnxruntime.dll / libonnxruntime.so* / libonnxruntime*.dylib); set it yourself to override. Without a pin, ML detection degrades to the non-ONNX tiers — and on Windows the bare DLL search can resolve to the Windows ML System32 build (1.17.x on Win11 24H2+), which deadlocks ONNX session init — see [Troubleshooting](https://github.com/docs/troubleshooting#windows-ml-content-detection-hangs-or-silently-falls-back). | auto-pinned |
