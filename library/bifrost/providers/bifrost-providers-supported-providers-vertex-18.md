---
title: "Vertex AI: Keys with OAuth Credentials"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/vertex.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Vertex AI: Keys with OAuth Credentials."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex-17.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex-19.md
---

# Vertex AI

> Source: https://docs.getbifrost.ai/providers/supported-providers/vertex.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Vertex AI: Keys with OAuth Credentials.

## Keys with OAuth Credentials

A key with a service account (auth_credentials), AWS workload identity, or no credentials at all (Application Default Credentials) lists the Model Garden catalog for the google, anthropic and mistralai publishers, every page, and then:

1. Keeps the catalog models the key's models allowlist allows. ["*"] keeps all of them, and a regex: entry such as "regex:^gemini-.*$" keeps every catalog model it matches.
2. Adds the key's aliases that the allowlist allows, with the alias target in the model's alias field. Fine-tuned endpoints and model IDs the catalog does not list appear this way.
3. Adds the exact models entries the catalog did not return.
4. Drops everything blacklisted_models blocks.

Publishers that are not available in the key's region are skipped.

## Keys with Only an API Key

An API key cannot list Model Garden, so a key with an API key and no OAuth credentials lists its own configuration without calling Vertex: the aliases its allowlist allows, and its exact models entries. A regex: entry lists no catalog models for such a key, although requests to the models it matches still work.

The one exception is a key with models: ["*"] and no aliases, which calls Model Garden with the gateway host's Application Default Credentials and fails if the host has none.

> [!NOTE]
>
> Model Garden lists one entry per model, not every model ID Vertex accepts. A
> model ID that works for requests but is not in the catalog, such as a dated or
> preview version, is listed only when it is an exact models entry or an alias.

## Example Configuration

> [tab] Catalog by Pattern
>
> ```json theme={null}
> {
>   "models": ["regex:^gemini-.*$"],
>   "vertex_key_config": {
>     "project_id": "my-project",
>     "region": "us-central1",
>     "auth_credentials": "env.VERTEX_CREDENTIALS"
>   }
> }
> ```
>
> Lists every Gemini model in the Model Garden catalog.

> [tab] All Models Plus a Fine-Tuned Endpoint
>
> ```json theme={null}
> {
>   "models": ["*"],
>   "aliases": {
>     "my-gemini-ft": { "model_id": "1234567890" }
>   },
>   "vertex_key_config": {
>     "project_id": "my-project",
>     "region": "us-central1",
>     "auth_credentials": "env.VERTEX_CREDENTIALS"
>   }
> }
> ```
>
> Lists the whole catalog plus my-gemini-ft, whose alias is 1234567890.

> [tab] API Key
>
> ```json theme={null}
> {
>   "value": "env.VERTEX_API_KEY",
>   "models": ["gemini-2.5-flash", "regex:^claude-.*"],
>   "aliases": {
>     "claude-fast": { "model_id": "claude-haiku-4-5" }
>   },
>   "vertex_key_config": {
>     "project_id": "my-project",
>     "region": "us-central1"
>   }
> }
> ```
>
> Lists gemini-2.5-flash and claude-fast. The regex:^claude-.* entry lists no other Claude models, but requests to any claude- model are allowed.

## Pagination

Bifrost reads every Model Garden page before filtering, and applies page_size and page_token to the combined list.
