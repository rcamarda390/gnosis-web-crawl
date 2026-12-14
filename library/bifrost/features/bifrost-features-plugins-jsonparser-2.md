---
title: "JSON Parser: Context Key for PerRequest Mode"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/plugins/jsonparser.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use JSON Parser: Context Key for PerRequest Mode."
relates_to:
  - by-subject/bifrost/features/bifrost-features-plugins-jsonparser.md
  - by-subject/bifrost/features/bifrost-features-plugins-jsonparser-3.md
---

# JSON Parser

> Source: https://docs.getbifrost.ai/features/plugins/jsonparser.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use JSON Parser: Context Key for PerRequest Mode.

## Context Key for PerRequest Mode

When using PerRequest mode, the plugin checks for the context key jsonparser.EnableStreamingJSONParser with a boolean value:

* true: Enable JSON parsing for this request
* false: Disable JSON parsing for this request
* Key not present: Disable JSON parsing for this request

Example:

```go theme={null}
import (
    "context"

    "github.com/maximhq/bifrost/plugins/jsonparser"
)

// Enable JSON parsing for this request
ctx := context.WithValue(context.Background(), jsonparser.EnableStreamingJSONParser, true)

// Disable JSON parsing for this request
ctx := context.WithValue(context.Background(), jsonparser.EnableStreamingJSONParser, false)

// No context key - JSON parsing disabled (default behavior)
ctx := context.Background()
```

## How It Works

The plugin implements an optimized parsePartialJSON function with the following steps:

1. Usage Check: Determines if processing should occur based on usage type and context
2. Validates Input: First tries to parse the string as valid JSON
3. Character Analysis: If invalid, processes the string character-by-character to track:
   * String boundaries (inside/outside quotes)
   * Escape sequences
   * Opening/closing braces and brackets
4. Auto-Completion: Adds missing closing characters in the correct order
5. Validation: Verifies the completed JSON is valid
6. Fallback: Returns original content if completion fails

## Memory Management

The plugin automatically manages memory by:

1. Accumulating Content: Stores partial JSON chunks with timestamps for each request
2. Periodic Cleanup: Runs a background goroutine that removes stale entries based on MaxAge
3. Request Completion: Automatically clears accumulated content when requests complete successfully
4. Configurable Intervals: Allows customization of cleanup frequency and retention periods

## Real-Life Streaming Example

Here's a practical example showing how the JSON parser plugin fixes broken JSON chunks in streaming responses:
