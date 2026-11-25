---
title: "Quickstart"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/quickstart.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Quickstart."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-quickstart-2.md
---

# Quickstart

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/quickstart.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Quickstart.

This guide gets you from zero to compressed LLM calls in under 5 minutes.

## 1. Install

```bash
npm install headroom-ai
```
```bash
# Python project or virtualenv: enough for compress(), no API key, no model download
pip install headroom-ai

# CLI, proxy and `headroom wrap` on your machine
uv tool install --python 3.13 "headroom-ai[all]"
```

[all] adds the proxy, the MCP server, the Kompress model and more; compress()
needs only the base package.

TypeScript SDK requires the proxy

The TypeScript SDK sends messages to a local Headroom proxy for compression. Start the proxy before using the TS SDK:

```bash
uv tool install --python 3.13 "headroom-ai[proxy]"
# or, inside a Python project: pip install "headroom-ai[proxy]"
headroom proxy --port 8787
```

The proxy runs the compression pipeline (Python) and exposes an HTTP API that the TS SDK calls.

## 2. Compress messages

```ts twoslash
import { compress } from 'headroom-ai';

const messages = [
  { role: 'system' as const, content: 'You analyze search results.' },
  { role: 'user' as const, content: 'Search for Python tutorials.' },
  {
    role: 'assistant' as const,
    content: null,
    tool_calls: [{
      id: 'call_1',
      type: 'function' as const,
      function: { name: 'search', arguments: '{"q": "python"}' },
    }],
  },
  {
    role: 'tool' as const,
    tool_call_id: 'call_1',
    content: JSON.stringify({
      results: Array.from({ length: 500 }, (_, i) => ({
        title: `Result ${i}`,
        snippet: `Description ${i}`,
        score: 100 - i,
      })),
    }),
  },
  { role: 'user' as const, content: 'What are the top 3 results?' },
];

const result = await compress(messages, {
  model: 'gpt-4o',
  baseUrl: 'http://localhost:8787',
});
```
```python
from headroom import compress
import json

messages = [
    {"role": "system", "content": "You analyze search results."},
    {"role": "user", "content": "Search for Python tutorials."},
    {
        "role": "assistant",
        "content": None,
        "tool_calls": [{
            "id": "call_1",
            "type": "function",
            "function": {"name": "search", "arguments": '{"q": "python"}'},
        }],
    },
    {
        "role": "tool",
        "tool_call_id": "call_1",
        "content": json.dumps({
            "results": [
                {"title": f"Result {i}", "snippet": f"Description {i}", "score": 100 - i}
                for i in range(500)
            ]
        }),
    },
    {"role": "user", "content": "What are the top 3 results?"},
]

result = compress(messages, model="gpt-4o")
```

No provider key needed to try it

The Python call runs in-process. HEADROOM_OFFLINE=1 makes it zero-network as
well (no update check, no model or pricing-table downloads):

## 2. Compress messages (cont. 1)

```bash
HEADROOM_OFFLINE=1 python -c "from headroom import compress; log='\n'.join(f'INFO step {i} ok' for i in range(3000))+'\nFATAL disk full'; r=compress([{'role':'user','content':'What failed?'},{'role':'assistant','content':None,'tool_calls':[{'id':'c1','type':'function','function':{'name':'logs','arguments':'{}'}}]},{'role':'tool','tool_call_id':'c1','content':log}], model='gpt-4o'); print(r.tokens_before, '->', r.tokens_after, 'FATAL kept:', 'FATAL' in str(r.messages))"
```

A [FastAPI endpoint](https://github.com/docs/fastapi) built on the same call is one page away.

## 3. Send to your LLM

Use the compressed messages exactly like the originals:

```ts twoslash
import OpenAI from 'openai';

const client = new OpenAI();

// result.messages from the previous step
const messages: any[] = [];

const response = await client.chat.completions.create({
  model: 'gpt-4o',
  messages,
});

console.log(response.choices[0].message.content);
```
```python
from openai import OpenAI

client = OpenAI()
response = client.chat.completions.create(
    model="gpt-4o",
    messages=result.messages,
)

print(response.choices[0].message.content)
```
