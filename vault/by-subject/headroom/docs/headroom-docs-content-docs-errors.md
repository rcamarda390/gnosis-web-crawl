---
title: "Error Handling"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/errors.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Error Handling."
relates_to: ["headroom-docs-content-docs-errors-2"]
---

# Error Handling

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/errors.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Error Handling.

Headroom provides explicit exceptions for debugging, with a core safety guarantee: **compression failures never break your LLM calls**. If compression fails, the original content passes through unchanged.

## Error Hierarchy

<Tabs groupId="lang" items={['TypeScript', 'Python']}>
<Tab value="TypeScript">

```
HeadroomError (base class)
  +-- HeadroomConnectionError   # Cannot reach proxy
  +-- HeadroomAuthError         # 401 from proxy
  +-- HeadroomCompressError     # Compression failed (with statusCode)
  +-- ConfigurationError        # Invalid configuration
  +-- ProviderError             # Provider issues
  +-- StorageError              # Storage failures
  +-- TokenizationError         # Token counting failed
  +-- CacheError                # Cache operations failed
  +-- ValidationError           # Validation failures
  +-- TransformError            # Transform execution failed
```

```ts twoslash
import {
  HeadroomError,
  HeadroomConnectionError,
  HeadroomAuthError,
  HeadroomCompressError,
  ConfigurationError,
  ProviderError,
  mapProxyError,
} from 'headroom-ai';
```

</Tab>
<Tab value="Python">

```
HeadroomError (base class)
  +-- ConfigurationError     # Invalid configuration
  +-- ProviderError          # Provider issues (unknown model, etc.)
  +-- StorageError           # Database/storage failures
  +-- CompressionError       # Compression failures (rare)
  +-- TokenizationError      # Token counting failed
  +-- CacheError             # Cache operations failed
  +-- ValidationError        # Setup validation failures
  +-- TransformError         # Transform execution failed
```

```python
from headroom import (
    HeadroomError,
    ConfigurationError,
    ProviderError,
    StorageError,
    CompressionError,
    TokenizationError,
    CacheError,
    ValidationError,
    TransformError,
)
```

</Tab>
</Tabs>

## Catching Errors

<Tabs groupId="lang" items={['TypeScript', 'Python']}>
<Tab value="TypeScript">

```ts twoslash
import { compress, HeadroomConnectionError, HeadroomAuthError, HeadroomCompressError, HeadroomError } from 'headroom-ai';

try {
  const result = await compress(messages, { model: 'gpt-4o' });
} catch (e) {
  if (e instanceof HeadroomConnectionError) {
    console.error('Cannot reach proxy:', e.message);
  } else if (e instanceof HeadroomAuthError) {
    console.error('Auth failed:', e.message);
  } else if (e instanceof HeadroomCompressError) {
    console.error(`Compress failed (${e.statusCode}):`, e.message);
  } else if (e instanceof HeadroomError) {
    console.error('Headroom error:', e.message, e.details);
  }
}
```

</Tab>
<Tab value="Python">

```python
from headroom import (
    HeadroomClient,
    HeadroomError,
    ConfigurationError,
    StorageError,
)

try:
    client = HeadroomClient(...)
    response = client.chat.completions.create(...)

except ConfigurationError as e:
    print(f"Config issue: {e}")
    print(f"Details: {e.details}")

except StorageError as e:
    print(f"Storage issue: {e}")
    # Headroom continues to work, just without metrics persistence

except HeadroomError as e:
    print(f"Headroom error: {e}")
```

</Tab>
</Tabs>

## ConfigurationError

Raised when configuration is invalid. In the Python SDK (0.37.0),
`ConfigurationError` is importable and exported from `headroom`, but
`HeadroomClient` itself does not currently raise it: an invalid
`default_mode` string is validated by the `HeadroomMode` enum and raises a
plain **`ValueError`**, not `ConfigurationError`.

<Tabs groupId="lang" items={['TypeScript', 'Python']}>
<Tab value="TypeScript">
```ts twoslash
import { ConfigurationError } from 'headroom-ai';

// ConfigurationError is thrown when the proxy returns
// a configuration_error type in its error response
```
</Tab>
<Tab value="Python">
```python
try:
    client = HeadroomClient(
        original_client=OpenAI(),
        provider=OpenAIProvider(),
        default_mode="invalid_mode",
    )
except ValueError as e:
    print(f"Invalid mode: {e}")
    # 'invalid_mode' is not a valid HeadroomMode
```
</Tab>
</Tabs>
