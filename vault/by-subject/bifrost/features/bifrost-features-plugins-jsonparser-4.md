---
title: "JSON Parser: Testing"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/plugins/jsonparser.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use JSON Parser: Testing."
relates_to: ["bifrost-features-plugins-jsonparser", "bifrost-features-plugins-jsonparser-3"]
---

# JSON Parser

> Source: https://docs.getbifrost.ai/features/plugins/jsonparser.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use JSON Parser: Testing.

## Testing

Run the test suite:

```bash theme={null}
cd plugins/jsonparser
go test -v
```

The tests cover:

* Plugin interface compliance
* Both usage types (AllRequests and PerRequest)
* Context-based enabling/disabling
* Streaming responses only (non-streaming responses are ignored)
* Various JSON completion scenarios
* Edge cases and error conditions
* Memory cleanup functionality with real and simulated requests
* Configuration options and default values

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
