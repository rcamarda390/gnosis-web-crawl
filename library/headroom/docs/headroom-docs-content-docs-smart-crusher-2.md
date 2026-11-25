---
title: "SmartCrusher: JSON objects and unchanged values (cont. 1)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/smart-crusher.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use SmartCrusher: JSON objects and unchanged values (cont. 1)."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-smart-crusher.md
  - by-subject/headroom/docs/headroom-docs-content-docs-smart-crusher-3.md
---

# SmartCrusher

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/smart-crusher.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use SmartCrusher: JSON objects and unchanged values (cont. 1).

## JSON objects and unchanged values (cont. 1)

The routing pipeline then applies the existing Rust JsonMinifier as a separate
lossless step when SmartCrusher leaves routed JSON unchanged. Savings are
attributed to json_minifier, not smart_crusher, and do not create structural
TOIN records. Minification removes only whitespace outside strings: key order,
duplicate keys, string escapes, and number spellings remain byte-stable. Repeating
the same input produces the same output; already-minified JSON is a no-op.
The native live-zone JSON-array arm follows the same explicit step; its existing
content-type and token-reduction gates still apply.
Because no information is offloaded, lossless minification does not store an
original or append a CCR retrieval marker: the forwarded value remains valid
JSON. A mixed document still reports mixed when its sections take different
routes, even if only its JSON section saves tokens.
Minification takes precedence over lossy fallbacks when it saves tokens;
already-compact input can still reach the existing fallback chain. For tool
results with CCR enabled, each changed lossy mixed section must carry its own
retrieval marker. Embedded JSON carries reversibility separately for each adopted
span: lossless minification needs no marker, while a marker on another span or
section does not authorize dropping its data. Candidates rejected by the token
benefit gate do not affect the adopted spans' reversibility. Rejected mixed
results do not enter the tool-result cache.

## Comparing historical TOIN data

Unchanged values do not produce new TOIN compression records, even when the
strategy contains a diagnostic about a skipped transformation. Older TOIN
aggregates may include object-scoring strategies, formatting-only changes, or
zero-savings lossless_only decisions from different implementations.

Do not compare those aggregates directly with current object-key-preserving
results or treat zero-savings decisions as successful compression. Compare the
same corpus and configuration on both revisions, report unchanged wide objects
separately from objects with transformed descendants, and identify the engine
revision. Existing TOIN history is retained; this change does not rewrite or
delete a user's learned state.

## Quick Start

```ts twoslash
import { compress } from "headroom-ai";

// SmartCrusher fires automatically for JSON tool outputs
const messages = [
  { role: "system" as const, content: "You are a helpful assistant." },
  { role: "user" as const, content: "Find errors in the last 24 hours" },
  {
    role: "tool" as const,
    content: JSON.stringify({ results: new Array(1000).fill({ status: "ok" }) }),
    tool_call_id: "call_1",
  },
];

const result = await compress(messages);
console.log(`Tokens saved: ${result.tokensSaved}`);
// SmartCrusher keeps errors, anomalies, and relevant items
```
```python
import json
from headroom import SmartCrusher

crusher = SmartCrusher()

# crush() takes a JSON string, not a dict
tool_output = json.dumps({"results": ["...1000 items..."]})

# Returns a CrushResult; the compressed JSON string is `.compressed`
result = crusher.crush(tool_output, query="user's question")
print(result.compressed)
print(result.strategy)  # e.g. "lossless:table(...)" or "smart_sample(1000->15)"
```

### Recovered tool output in the Python message transform

SmartCrusher.apply(messages, tokenizer) preserves recognized
headroom_retrieve results byte for byte when their call ID matches the
originating assistant call. The originating identity is resolved with the
shared wrapper parser for both OpenAI tool_calls/arguments and Anthropic
tool_use/input, including Hermes tool_call bridges and retrieval calls
inside execute, exec, or functions.exec.

Other wrapper output remains compressible; an unrecognized or ambiguous
wrapper does not gain a blanket recovery exemption. Keep the originating
assistant call in the message history so the result can be identified.
The context-free crush(json_string) API has no originating-call history and
does not provide this message-level exemption.
