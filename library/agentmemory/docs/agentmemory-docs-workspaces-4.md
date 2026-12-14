---
title: "Private and team workspaces: Correct a decision"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/workspaces.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use Private and team workspaces: Correct a decision."
relates_to:
  - by-subject/agentmemory/docs/agentmemory-docs-workspaces.md
  - by-subject/agentmemory/docs/agentmemory-docs-workspaces-3.md
  - by-subject/agentmemory/docs/agentmemory-docs-workspaces-5.md
---

# Private and team workspaces

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/workspaces.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use Private and team workspaces: Correct a decision.

## Correct a decision

A writer can attach an optional summary of up to 2,048 characters when saving a batch. It is scrubbed with the message text. Search indexes it with the first passage and returns it separately from the original content. Summaries are supplied by the writer. Verify them against the stored messages.

To replace a batch, save a new event with a new eventId and set supersedes to the earlier batch ID. This operation requires both write and forget in a shared team. Two different corrections of the same batch cannot both succeed. The second returns 409. Retry the same correction with the same event ID and payload for idempotent delivery.

Search and windows use only current batches. A direct get of a superseded batch includes supersededBy beside record. Follow the link to find the replacement. A window anchored on the outdated batch returns 409. Export includes live historical versions with their replacement IDs. Forgetting a replacement removes its text and summary and retains the link on its tombstone, so earlier decisions stay superseded. A link can point to a forgotten record. Correcting a batch keeps the historical text available by ID. To remove that text, forget the corresponding version explicitly.

## Use local semantic search

The default lexical ranking needs no model. For semantic matches, start the [optional Python worker](https://github.com/rohitg00/agentmemory/blob/v0.9.36/examples/workers/python/embed.py) on the trusted engine. It uses the CPU, verifies the model and tokenizer by SHA-256 and sends no text to a model service. Download the two files once. Set the engine URL and namespace to match the daemon. The values below are the defaults for port 3111.

```sh
export AGENTMEMORY_EMBED_DIR="$HOME/.agentmemory/models/bge-small-en-v1.5"
mkdir -p "$AGENTMEMORY_EMBED_DIR"
base=https://huggingface.co/Qdrant/bge-small-en-v1.5-onnx-Q/resolve/aa8f8b060edb00e03bfdd08813a2949946c8ba55
for file in model_optimized.onnx tokenizer.json; do
  curl -fsSL "$base/$file" -o "$AGENTMEMORY_EMBED_DIR/$file" || exit 1
done
export AGENTMEMORY_III_URL=ws://127.0.0.1:49134
export AGENTMEMORY_III_NAMESPACE=agentmemory-3111
uv run --python 3.12 examples/workers/python/embed.py
```

Send {"op":"search","team":"atlas","project":"release","query":"billing","ranking":"hybrid","limit":5} to the workspace endpoint. The same option works with workspace_search over either MCP transport. A hybrid request with candidates returns 503 if the embedding worker fails. To retry with word matches only, request ranking: "lexical".

Hybrid search ranks up to 1,024 passages totaling at most 131,072 UTF-16 code units after filters by cosine similarity plus a bounded bonus for the leading 100 lexical matches. With expansion enabled, a strong adjacent match by a different role can also raise a short reply in the ranking. This uses the original scores once and never brings back excluded passages. For larger scopes hybrid search reorders only those 100 lexical matches. It applies the requested limit last. A high similarity does not establish that a claim is true. Check the original source. The first search can take several seconds. Passage vectors stay in the scoped in-memory index until a write, deletion, eviction or restart. Queries are embedded on each request.

## Use local semantic search (cont. 1)

A trusted worker written in any language can register workspace::embed with the same iii namespace. Its input is {texts: string[]} with 1 to 32 scrubbed texts. Return {model: string, vectors: number[][]} in input order. Each vector needs 1 to 4,096 finite coordinates and a nonzero norm. Give each model and preprocessing configuration its own stable identifier. Only run workers authorized to process private text for the whole instance. The caller cannot select an endpoint or a worker.
