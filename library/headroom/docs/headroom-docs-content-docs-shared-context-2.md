---
title: "SharedContext: Framework Examples"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/shared-context.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use SharedContext: Framework Examples."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-shared-context.md
---

# SharedContext

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/shared-context.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-11-25 · Task: Use SharedContext: Framework Examples.

## Framework Examples

SharedContext is framework-agnostic. It works anywhere context moves between agents.

### CrewAI

```python
from headroom import SharedContext

ctx = SharedContext()

# After researcher task completes
ctx.put("findings", researcher_task.output.raw)

# Coder task gets compressed context
coder_context = ctx.get("findings")
```

### LangGraph

```python
from headroom import SharedContext

ctx = SharedContext()

def researcher_node(state):
    result = do_research()
    ctx.put("research", result)
    return {"research_summary": ctx.get("research")}

def coder_node(state):
    # Compressed summary in state, full details on demand
    full = ctx.get("research", full=True)
    return {"code": write_code(full)}
```

### OpenAI Agents SDK

```python
from headroom import SharedContext

ctx = SharedContext()

def compress_handoff(messages):
    for msg in messages:
        if len(msg.content) > 1000:
            ctx.put(msg.id, msg.content)
            msg.content = ctx.get(msg.id)
    return messages

handoff(agent=coder, input_filter=compress_handoff)
```

## How It Works

Under the hood, put() calls headroom.compress() -- the same pipeline used by the Headroom proxy -- and stores the original in memory. get() returns the compressed version. get(full=True) returns the original.

The compression pipeline routes content to the best compressor:

- JSON arrays -- SmartCrusher (70-95% compression)
- Code -- CodeCompressor (AST-aware)
- Text -- Kompress (ModernBERT-based) or passthrough
