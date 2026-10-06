---
title: "API Reference: Errors"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/api-reference.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use API Reference: Errors."
relates_to: ["headroom-docs-content-docs-api-reference", "headroom-docs-content-docs-api-reference-6"]
---

# API Reference

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/api-reference.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use API Reference: Errors.

## Errors

<Tabs groupId="lang" items={['TypeScript', 'Python']}>
<Tab value="TypeScript">

| Exception | Meaning |
|-----------|---------|
| `HeadroomError` | Base class for all errors |
| `HeadroomConnectionError` | Cannot reach proxy |
| `HeadroomAuthError` | 401 from proxy |
| `HeadroomCompressError` | Compression failed (includes `statusCode`, `errorType`) |
| `ConfigurationError` | Invalid configuration |
| `ProviderError` | Provider issues |
| `StorageError` | Storage failures |
| `TokenizationError` | Token counting failed |
| `CacheError` | Cache operations failed |
| `ValidationError` | Validation failures |
| `TransformError` | Transform execution failed |

Use `mapProxyError(status, type, message)` to convert proxy error responses to the correct class.

</Tab>
<Tab value="Python">

| Exception | Meaning |
|-----------|---------|
| `HeadroomError` | Base class for all Headroom errors |
| `ConfigurationError` | Invalid config values |
| `ProviderError` | Provider issue (unknown model, etc.) |
| `StorageError` | Database issue |
| `CompressionError` | Compression failed (rare) |
| `ValidationError` | Setup validation failed |

All exceptions include a `details` dict with additional context.

</Tab>
</Tabs>

---

## Utilities

### Tokenizer

```python
from headroom import Tokenizer, count_tokens_text, count_tokens_messages, OpenAIProvider

provider = OpenAIProvider()
token_counter = provider.get_token_counter("gpt-4o")

# Quick counting
tokens = count_tokens_text("Hello, world!", token_counter)

# With tokenizer instance
tokenizer = Tokenizer(token_counter, "gpt-4o")
tokens = tokenizer.count_text("Hello")
tokens = tokenizer.count_messages(messages)
```

### generate_report()

Generate HTML/Markdown reports from stored metrics:

```python
from headroom import generate_report

report = generate_report(
    store_url="sqlite:///headroom.db",
    format="html",
    period="day",
)
```

---

## TypeScript Message Types

<TypeTable type={{
  role: { type: '"system" | "user" | "assistant" | "tool"', description: 'The role of the message sender' },
  content: { type: 'string | ContentPart[] | null', description: 'Message content (string, content parts array, or null for tool-calling assistant messages)' },
  tool_calls: { type: 'ToolCall[]', description: 'Tool calls made by the assistant (assistant messages only)' },
  tool_call_id: { type: 'string', description: 'ID of the tool call this message responds to (tool messages only)' },
}} />

The TypeScript SDK uses the standard OpenAI message format with `SystemMessage`, `UserMessage`, `AssistantMessage`, and `ToolMessage` variants.
