---
title: "Troubleshooting"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/troubleshooting.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Troubleshooting."
relates_to: ["headroom-docs-content-docs-troubleshooting-2"]
---

# Troubleshooting

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/troubleshooting.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Troubleshooting.

Solutions for common Headroom issues.

## Proxy will not start

**Symptom**: `headroom proxy` fails or hangs.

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

**Symptom**: `curl: (7) Failed to connect to localhost port 8787`

```bash
# Verify proxy is running
curl http://localhost:8787/health

# Check if proxy started on a different port
ps aux | grep headroom
```

## Proxy returns errors for some requests

**Symptom**: Some requests work, others fail with 502/503.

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

**Symptom**: On Windows 11 24H2+, every proxied request stalls (historically
`Optimization failed: TimeoutError`), or the first detection in each process
burns ~5 seconds and compression quality drops because detection runs on the
non-ML fallback tiers. The proxy log may show
`magika ONNX session init timed out`.

**Cause**: The Rust core loads ONNX Runtime dynamically. Without
`ORT_DYLIB_PATH`, the bare Windows DLL search resolves `onnxruntime.dll` to
`C:\Windows\System32\onnxruntime.dll` — the Windows ML OS component (1.17.x),
which deadlocks ort session initialization instead of returning an error.

**Fix**: Headroom pins `ORT_DYLIB_PATH` automatically at import time to the
DLL inside the `onnxruntime` pip package (included in `headroom-ai[proxy]`).
Confirm in the startup log:

```
Pinned ORT_DYLIB_PATH to bundled ONNX Runtime: ...\onnxruntime\capi\onnxruntime.dll
```

If the pin is skipped (library install without `onnxruntime`), either install
it or point the variable at any modern ONNX Runtime yourself:

```powershell
pip install onnxruntime
# or
$env:ORT_DYLIB_PATH = "C:\path\to\onnxruntime.dll"
```

`HEADROOM_MAGIKA_INIT_TIMEOUT_SECS` (default `5`) bounds the init as a safety
net; on timeout detection degrades to non-ML tiers for the process lifetime.

## No Token Savings

**Symptom**: `stats['session']['tokens_saved_total']` is 0.

**Diagnosis**:

```python
stats = client.get_stats()
print(f"Mode: {stats['config']['mode']}")          # Should be "optimize"
print(f"SmartCrusher: {stats['transforms']['smart_crusher_enabled']}")
```

**Common causes**:

- Mode is `audit` (observation only, no modifications)
- Messages do not contain tool outputs
- Tool outputs are below the 200-token threshold
- Data is not compressible (high uniqueness, code, grep results)

**Solutions**:

<Tabs groupId="lang" items={['TypeScript', 'Python']}>
<Tab value="TypeScript">
```ts twoslash
import { compress } from 'headroom-ai';

// Ensure the proxy is running in optimize mode
// (default, unless --no-optimize was passed)
const result = await compress(messages, { model: 'gpt-4o' });
console.log(`Saved: ${result.tokensSaved} tokens`);
console.log(`Compressed: ${result.compressed}`);
```
</Tab>
<Tab value="Python">
```python
# 1. Ensure mode is "optimize"
client = HeadroomClient(
    original_client=OpenAI(),
    provider=OpenAIProvider(),
    default_mode="optimize",  # NOT "audit"
)

# 2. Or override per-request
response = client.chat.completions.create(
    model="gpt-4o",
    messages=messages,
    headroom_mode="optimize",
)

# 3. Lower the compression threshold
config = HeadroomConfig()
config.smart_crusher.min_tokens_to_crush = 100  # Default is 200
```
</Tab>
</Tabs>
