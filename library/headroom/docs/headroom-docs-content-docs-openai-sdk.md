---
title: "OpenAI SDK"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/openai-sdk.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use OpenAI SDK."
relates_to:
---

# OpenAI SDK

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/openai-sdk.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use OpenAI SDK.

Headroom wraps the OpenAI Node.js SDK to automatically compress messages before every chat.completions.create() call. All other methods (embeddings, images, audio) pass through unchanged.

## Installation

```bash
npm install headroom-ai openai
```

Proxy required

The TypeScript SDK sends messages to a local Headroom proxy for compression. Start the proxy before using the SDK:

```bash
pip install "headroom-ai[proxy]"
headroom proxy
```

## Quick start

```ts twoslash
import { withHeadroom } from 'headroom-ai/openai';
import OpenAI from 'openai';

const client = withHeadroom(new OpenAI());

// Messages are compressed automatically before sending
const response = await client.chat.completions.create({
  model: 'gpt-4o',
  messages: longConversation,
});
```

That's it. Every call to client.chat.completions.create() compresses the messages first. The response format is identical to the unwrapped client.

## How it works

withHeadroom() returns a proxy around your OpenAI client that intercepts chat.completions.create():

1. Extracts messages from the request params
2. Sends them to the Headroom proxy's [POST /v1/compress](https://github.com/docs/proxy#post-v1compress) endpoint
3. Replaces the original messages with the compressed result
4. Forwards the request to OpenAI as normal

The SDK talks to a local proxy, which is why no extra configuration is needed: /v1/compress is loopback-only by default (in a container, host traffic arriving from the bridge gateway is admitted when HEADROOM_PROXY_TOKEN or HEADROOM_ALLOW_UNAUTHENTICATED_BIND=1 is set, as the shipped launchers do). If you move the proxy to another host, set HEADROOM_COMPRESS_ALLOW_REMOTE=1 on it or requests come back 404.

All other client methods are untouched:

```ts twoslash
import { withHeadroom } from 'headroom-ai/openai';
import OpenAI from 'openai';

const client = withHeadroom(new OpenAI());

// These pass through unchanged
const embedding = await client.embeddings.create({
  model: 'text-embedding-3-small',
  input: 'Hello world',
});
```

## Options

Pass compression options as the second argument:

```ts twoslash
import { withHeadroom } from 'headroom-ai/openai';
import OpenAI from 'openai';

const client = withHeadroom(new OpenAI(), {
  model: 'gpt-4o',
  baseUrl: 'http://localhost:8787',
});
```

## Streaming

Streaming works normally. Compression happens before the request is sent:

```ts twoslash
import { withHeadroom } from 'headroom-ai/openai';
import OpenAI from 'openai';

const client = withHeadroom(new OpenAI());

const stream = await client.chat.completions.create({
  model: 'gpt-4o',
  messages: longConversation,
  stream: true,
});

for await (const chunk of stream) {
  process.stdout.write(chunk.choices[0]?.delta?.content ?? '');
}
```

## Tool calling

Tool call messages and tool results are compressed like any other message content. Large tool outputs (JSON arrays, logs) see the biggest savings:

```ts twoslash
import { withHeadroom } from 'headroom-ai/openai';
import OpenAI from 'openai';

const client = withHeadroom(new OpenAI());

const response = await client.chat.completions.create({
  model: 'gpt-4o',
  messages: [
    { role: 'user', content: 'Search for recent errors' },
    {
      role: 'assistant',
      content: null,
      tool_calls: [{ id: 'call_1', type: 'function', function: { name: 'search', arguments: '{"q":"errors"}' } }],
    },
    {
      role: 'tool',
      tool_call_id: 'call_1',
      content: hugeJsonResult, // Compressed automatically
    },
  ],
  tools: [{ type: 'function', function: { name: 'search', parameters: {} } }],
});
```
