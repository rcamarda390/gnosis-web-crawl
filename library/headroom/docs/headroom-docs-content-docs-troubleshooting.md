---
title: "Troubleshooting"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/troubleshooting.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Troubleshooting."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-troubleshooting-2.md
---

# Troubleshooting

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/troubleshooting.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Troubleshooting.

Solutions for common Headroom issues.

## Proxy will not start

Symptom: headroom proxy fails or hangs.

```bash
# Check if port is already in use
lsof -i :8787

# Try a different port
headroom proxy --port 8788

# Check for missing dependencies
pip install "headroom-ai[proxy]"

# Run with debug logging
headroom proxy --log-file ~/.headroom/logs/proxy.jsonl --log-messages
```

## Connection refused when calling proxy

Symptom: curl: (7) Failed to connect to localhost port 8787

```bash
# Verify proxy is running
curl http://localhost:8787/health

# Check if proxy started on a different port
ps aux | grep headroom
```

## Dashboard / doctor point at the wrong port

Symptom: headroom wrap ... reports the proxy on 8788 (or another port), but
headroom dashboard opens http://127.0.0.1:8787/dashboard, which shows nothing.

wrap does not always use 8787: a Copilot-subscription session takes a dedicated
port so it never claims the shared one, and any wrap falls forward to the next free
port when 8787 is already bound.

headroom dashboard and headroom inspect auto-detect the most recently started live
wrap session, so this normally resolves itself. headroom doctor keeps the requested port
and reports a live proxy found elsewhere, along with the command to rerun it against that
port. If a read command still lands on the wrong port, an explicit value is overriding
detection — check it:

```bash
# An exported HEADROOM_PORT always wins over auto-detection
echo $HEADROOM_PORT

# Which ports have live wrap sessions registered
ls ~/.headroom/clients/

# Confirm which one actually answers
curl -s http://127.0.0.1:8788/health

# Force a specific port
headroom dashboard --port 8788
```

## Proxy returns errors for some requests

Symptom: Some requests work, others fail with 502/503.

```bash
# Check proxy logs for the actual error
headroom proxy --log-file ~/.headroom/logs/proxy.jsonl --log-messages

# Verify API key is set
echo $OPENAI_API_KEY   # or ANTHROPIC_API_KEY

# Test the underlying API directly
curl https://api.openai.com/v1/models \
  -H "Authorization: Bearer $OPENAI_API_KEY"
```

## Windows: ML content detection hangs or silently falls back

Symptom: On Windows 11 24H2+, every proxied request stalls (historically
Optimization failed: TimeoutError), or the first detection in each process
burns ~5 seconds and compression quality drops because detection runs on the
non-ML fallback tiers. The proxy log may show
magika ONNX session init timed out.

Cause: The Rust core loads ONNX Runtime dynamically. Without
ORT_DYLIB_PATH, the bare Windows DLL search resolves onnxruntime.dll to
C:\Windows\System32\onnxruntime.dll — the Windows ML OS component (1.17.x),
which deadlocks ort session initialization instead of returning an error.

Fix: Headroom pins ORT_DYLIB_PATH automatically at import time to the
DLL inside the onnxruntime pip package (included in headroom-ai[proxy]).
Confirm in the startup log:

```
Pinned ORT_DYLIB_PATH to bundled ONNX Runtime: ...\onnxruntime\capi\onnxruntime.dll
```

If the pin is skipped (library install without onnxruntime), either install
it or point the variable at any modern ONNX Runtime yourself:

```powershell
pip install onnxruntime
# or
$env:ORT_DYLIB_PATH = "C:\path\to\onnxruntime.dll"
```

HEADROOM_MAGIKA_INIT_TIMEOUT_SECS (default 5) bounds the init as a safety
net; on timeout detection degrades to non-ML tiers for the process lifetime.
