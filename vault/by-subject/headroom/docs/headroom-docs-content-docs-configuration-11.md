---
title: "Configuration: Provider-Specific Settings"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/configuration.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Configuration: Provider-Specific Settings."
relates_to: ["headroom-docs-content-docs-configuration", "headroom-docs-content-docs-configuration-10"]
---

# Configuration

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/configuration.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Configuration: Provider-Specific Settings.

## Provider-Specific Settings

Provider classes configure token counting and context/pricing overrides, not
cache toggles -- provider-specific cache optimization (Anthropic
`cache_control` breakpoints, OpenAI prefix stabilization, Google
`CachedContent`) is controlled by `enable_cache_optimizer` on `HeadroomClient`
(see [SDK Configuration](#sdk-configuration) above), which auto-detects the
right strategy from the provider you pass in.

<Tabs groupId="lang" items={['OpenAI', 'Anthropic', 'Google']}>
<Tab value="OpenAI">
```python
from headroom import OpenAIProvider

provider = OpenAIProvider(
    context_limits={"gpt-4o": 128000},
)
```
</Tab>
<Tab value="Anthropic">
```python
from headroom import AnthropicProvider
from anthropic import Anthropic

provider = AnthropicProvider(
    # Optional: enables accurate token counting via Anthropic's Token Count API
    client=Anthropic(),
)
```
</Tab>
<Tab value="Google">
```python
from headroom.providers import GoogleProvider

# Optional: pass a configured google.generativeai module for API-based
# token counting via countTokens; omit for estimation-based counting.
provider = GoogleProvider()
```
</Tab>
</Tabs>

## Tool Profiles

Skip or customize compression for specific tools:

```python
response = client.chat.completions.create(
    model="gpt-4o",
    messages=messages,
    headroom_tool_profiles={
        "important_tool": {"skip_compression": True},
        "search_tool": {"max_items_after_crush": 25},
    },
)
```

## Configuration Precedence

Settings are applied in this order (later overrides earlier):

1. Default values
2. Environment variables
3. SDK constructor arguments
4. Per-request overrides

## Validation

Validate your configuration at startup:

```python
result = client.validate_setup()

if not result["valid"]:
    print("Configuration issues:")
    for check in ("provider", "storage", "config", "cache_optimizer"):
        if result[check]["error"]:
            print(f"  - {check}: {result[check]['error']}")
```
