---
title: "Troubleshooting: Windows: Defender blocks ast-grep-cli (sg.exe) during install (cont. 1)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/troubleshooting.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Troubleshooting: Windows: Defender blocks ast-grep-cli (sg.exe) during install (cont. 1)."
relates_to: ["headroom-docs-content-docs-troubleshooting", "headroom-docs-content-docs-troubleshooting-5", "headroom-docs-content-docs-troubleshooting-7"]
---

# Troubleshooting

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/troubleshooting.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Troubleshooting: Windows: Defender blocks ast-grep-cli (sg.exe) during install (cont. 1).

## Windows: Defender blocks ast-grep-cli (sg.exe) during install (cont. 1)

4. **Report the false positive to Microsoft** so a corrected signature ships for everyone: submit `sg.exe` at the [Microsoft Security Intelligence sample submission](https://www.microsoft.com/en-us/wdsi/filesubmission) page.

## uv build errors: "src does not appear to be a Python project"

**Symptom**: `uv tool install "headroom-ai[all]"` fails to build a dependency (commonly `litellm` or `cryptography`) with:

```text
error: Failed to build: <package>==<version>
Caused by: `src does not appear to be a Python project, as neither `pyproject.toml`
nor `setup.py` are present`
```

or a wheel install fails with `Unknown wheel data type: .DS_Store`.

**Cause**: Corrupted or stale entries in uv's local build/wheel cache, not a Headroom dependency-pin problem. Headroom does not pin exact versions of `litellm` or `cryptography` that would trigger this.

**Fix**: clear uv's cache and reinstall:

```bash
uv cache clean
uv tool install "headroom-ai[all]"
```

To clear the cache for just one package instead:

```bash
uv cache clean litellm
```

If the failure is specifically for `ast-grep-cli==0.44.1`, that release is already excluded by Headroom's dependency pin (`ast-grep-cli>=0.30.0,!=0.44.1`) due to a compromised supply-chain build ([ast-grep/ast-grep#2799](https://github.com/ast-grep/ast-grep/issues/2799)) — `uv cache clean` and a plain reinstall should pick up a safe version automatically.

## Provider-Specific Issues

### OpenAI: Invalid API key

```python
import os
from openai import OpenAI

api_key = os.environ.get("OPENAI_API_KEY")
if not api_key:
    raise ValueError("OPENAI_API_KEY not set")

client = HeadroomClient(
    original_client=OpenAI(api_key=api_key),
    provider=OpenAIProvider(),
)
```

### Anthropic: Authentication error

```python
import os
from anthropic import Anthropic

api_key = os.environ.get("ANTHROPIC_API_KEY")
client = HeadroomClient(
    original_client=Anthropic(api_key=api_key),
    provider=AnthropicProvider(),
)
```

### Unknown model warnings

```python
# For custom/fine-tuned models, specify context limit
client = HeadroomClient(
    original_client=OpenAI(),
    provider=OpenAIProvider(),
    model_context_limits={
        "ft:gpt-4o-2024-08-06:my-org::abc123": 128000,
        "my-custom-model": 32000,
    },
)
```

## ValidationError on Setup

```python
result = client.validate_setup()
print(result)

# Common issues:
# {"provider": {"ok": False, "error": "No API key"}}
#   -> Set OPENAI_API_KEY or pass api_key to OpenAI()
#
# {"storage": {"ok": False, "error": "unable to open database"}}
#   -> Check path permissions, use :memory: for testing
#
# {"config": {"ok": False, "error": "Invalid mode"}}
#   -> Use "audit" or "optimize" only
```

For testing, use in-memory storage:

```python
client = HeadroomClient(
    original_client=OpenAI(),
    provider=OpenAIProvider(),
    store_url="sqlite:///:memory:",
)
```
