---
title: "Error Handling: ProviderError"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/errors.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Error Handling: ProviderError."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-errors.md
  - by-subject/headroom/docs/headroom-docs-content-docs-errors-3.md
---

# Error Handling

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/errors.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-11-25 · Task: Use Error Handling: ProviderError.

## ProviderError

Reserved for provider-specific issues, but not currently raised anywhere in
the SDK. In particular, an unknown model name does not raise
ProviderError: Provider.get_context_limit() is documented to "never
raise an exception -- uses sensible defaults for unknown models," and only
logs a one-time WARNING naming the fallback it used.

```python
import logging
logging.basicConfig(level=logging.WARNING)

# Does NOT raise ProviderError -- falls back to a default context limit
# and logs: WARNING:headroom.providers.openai:Unknown OpenAI model
# 'unknown-model-xyz': using default limit (...). To configure explicitly,
# set HEADROOM_MODEL_LIMITS env var or add to ~/.headroom/models.json
response = client.chat.completions.create(
    model="unknown-model-xyz",
    messages=[...],
)
```

## StorageError

Reserved for database/storage failures. HeadroomClient.get_metrics() and
get_summary() currently delegate straight to the storage backend
(headroom/client.py) without wrapping failures in StorageError, so a
broken database today surfaces as the underlying driver's own exception
(for example sqlite3.OperationalError) rather than StorageError. Catch
the base HeadroomError -- or Exception around storage calls specifically
-- until that wrapping lands.

```python
try:
    metrics = client.get_metrics()
except Exception as e:
    metrics = []  # Continue without historical metrics
```

## CompressionError

Reserved for compression failures. As of 0.37.0 this class is exported but
not raised anywhere in the codebase -- there is no "strict mode" that
triggers it. Compression failures are instead caught internally by broad
except Exception handlers throughout headroom/transforms/, which fail
open and return the original, uncompressed content. This is what backs the
safety guarantee below.

## HeadroomConnectionError (TypeScript)

Raised when the TypeScript SDK cannot connect to the Headroom proxy.

```ts twoslash
import { compress, HeadroomConnectionError } from 'headroom-ai';

try {
  await compress(messages, { model: 'gpt-4o' });
} catch (e) {
  if (e instanceof HeadroomConnectionError) {
    console.error('Is the proxy running? Start with: headroom proxy');
  }
}
```

## Proxy Error Mapping

The TypeScript SDK automatically maps proxy error responses to the correct error class:

| HTTP Status | Proxy Error Type | TypeScript Class |
|-------------|-----------------|-----------------|
| 401 | -- | HeadroomAuthError |
| 4xx/5xx | configuration_error | ConfigurationError |
| 4xx/5xx | provider_error | ProviderError |
| 4xx/5xx | storage_error | StorageError |
| 4xx/5xx | tokenization_error | TokenizationError |
| 4xx/5xx | cache_error | CacheError |
| 4xx/5xx | validation_error | ValidationError |
| 4xx/5xx | transform_error | TransformError |
| 4xx/5xx | (other) | HeadroomCompressError |

The mapProxyError() function handles this mapping:

```ts twoslash
import { mapProxyError } from 'headroom-ai';

const error = mapProxyError(400, 'configuration_error', 'Invalid mode');
// Returns a ConfigurationError instance
```

## Error Details

All Headroom exceptions include a details dict/object with additional context:

```ts twoslash
import { HeadroomError } from 'headroom-ai';

// HeadroomError.details is Record<string, any> | undefined
// HeadroomCompressError also has .statusCode and .errorType
```
```python
try:
    client = HeadroomClient(...)
except HeadroomError as e:
    print(f"Error: {e}")
    print(f"Type: {type(e).__name__}")
    print(f"Details: {e.details}")
    # Details might include:
    # - field: which config field caused the error
    # - provider: which provider was involved
    # - model: which model was requested
    # - original_error: underlying exception
```

## Safety Guarantee

If compression fails, the original content passes through unchanged. Your LLM calls never fail due to Headroom:

```python
messages = [
    {"role": "tool", "content": "malformed json {{{"}
]

# This will NOT raise an exception
# The malformed content passes through unchanged
response = client.chat.completions.create(
    model="gpt-4o",
    messages=messages,
)
```
