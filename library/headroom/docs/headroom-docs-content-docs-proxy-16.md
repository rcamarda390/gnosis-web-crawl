---
title: "Proxy Server: POST /v1/compress (cont. 5)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Proxy Server: POST /v1/compress (cont. 5)."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-15.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-17.md
---

# Proxy Server

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Proxy Server: POST /v1/compress (cont. 5).

## POST /v1/compress (cont. 5)

When Headroom proxies a request itself it watches the provider's cache hit rate turn over turn and freezes the already-cached prefix. Without config.session_id, /v1/compress cannot do that: it sees one isolated call and has no idea what the provider already cached. You have two options — let Headroom keep the state (session mode, below) or keep it yourself with frozen_message_count, which the rest of this section covers.

The provider caches the bytes you forwarded. Compression changed those bytes, so your original messages and the ones the provider cached are no longer the same thing — and it is the forwarded version you have to keep reproducing. Send the pristine originals again next turn and the provider sees a different prefix and re-reads it from scratch. On Anthropic a cache read is ~90% cheaper than fresh input, so that can easily cost more than the compression saves.

Compression is also not uniform over a conversation: how hard a message is compressed depends partly on how far it now sits from the end, so an older tool result can fall outside the recent-read protection window as the conversation grows and be compressed harder than it was last turn. Another reason not to rely on re-compression reproducing earlier output.

Two rules:

1. Pass config.frozen_message_count — how many leading messages the provider has already cached.
2. Send back your own previous output, not the original messages. frozen_message_count returns those leading messages *exactly as you passed them in* — it pins whatever you hand it. Hand it pristine originals and you get pristine originals back, which is precisely the prefix the provider does not have.

## POST /v1/compress (cont. 6)

```python
# Keep what you FORWARDED, not what you started with.
forwarded: list[dict] = []

def next_turn(new_messages: list[dict]) -> list[dict]:
    body = {
        "messages": forwarded + new_messages,
        "model": "claude-sonnet-4-6",
        # Everything already forwarded is already cached upstream — pin it.
        "config": {"frozen_message_count": len(forwarded)},
    }
    result = requests.post(f"{proxy}/v1/compress", json=body).json()
    forwarded[:] = result["messages"]   # becomes next turn's frozen prefix
    return forwarded
```

Re-sending pristine messages every turn silently busts the cache

Compressing the full original conversation on each turn looks correct — you get a 200 and a positive tokens_saved — but the leading messages come back different from the ones the provider cached. You pay for compression *and* for a cache miss. Nothing in the response tells you this happened; watch your provider's cache-read tokens.

Also for multi-turn callers:

- Leave config.mode unset. The default is marker-free, which is what a forward-only caller wants.
- Send the real model name so the tokenizer and context limit resolve correctly — including gateway-prefixed forms.
- protect_recent is not a substitute. It guards the newest messages; frozen_message_count guards the oldest, which is the cached end.

#### Session mode

## POST /v1/compress (cont. 7)

Pass config.session_id and Headroom keeps the conversation's replay state itself — the same per-session compression cache and prefix tracker the proxy path uses — so a gateway that owns routing can resend the raw conversation every turn and still get a byte-identical prefix back. Whatever this endpoint previously returned for the session is treated as the provider's cache contract: every already-returned message comes back unchanged, even where recompressing it would do better, and only the new tail is compressed. Message cache_control markers stay where you put them. If you send none, none come back. An explicit config.frozen_message_count still wins when it is larger.

```json
{
  "messages": [{ "role": "user", "content": "..." }],
  "model": "claude-sonnet-4-6",
  "config": { "session_id": "conv-8f1c" }
}
```

The response gains a session object:

```json
"session": { "id": "conv-8f1c", "frozen_message_count": 12, "cached_prefix_replayed": false }
```
