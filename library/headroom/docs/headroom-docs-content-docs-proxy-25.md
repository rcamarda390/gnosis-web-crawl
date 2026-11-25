---
title: "Proxy Server: Google Vertex AI"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Proxy Server: Google Vertex AI."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-24.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-26.md
---

# Proxy Server

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Proxy Server: Google Vertex AI.

## Google Vertex AI

--backend vertex_ai delegates to [LiteLLM](https://docs.litellm.ai/docs/providers/vertex),
which brings two requirements that are easy to miss:

1. Install the Vertex SDK. google-cloud-aiplatform ships in the dedicated
[vertex] extra, kept out of [proxy] because it and its transitive tree add
roughly 175 MB and only this backend needs it:

```bash
pip install "headroom-ai[proxy,vertex]"
```

Without it the proxy refuses to start, naming the fix and exiting 2:

```text
Cannot start proxy: Vertex backend selected but the Vertex SDK is missing. ...
```

This is a startup check rather than a per-request failure, because the backend
would otherwise construct cleanly and then fail on every call with an opaque
litellm.BadRequestError: … No module named 'vertexai'.

2. Set the LiteLLM project/location variables. LiteLLM reads the GCP project
and region from VERTEXAI_PROJECT / VERTEXAI_LOCATION — these are not the
standard Google Cloud variables (GOOGLE_CLOUD_PROJECT / GOOGLE_CLOUD_LOCATION)
used by gcloud and current Google SDKs:

```bash
export GOOGLE_APPLICATION_CREDENTIALS=/path/to/service-account.json  # or use ADC
export VERTEXAI_PROJECT=<your-gcp-project>
export VERTEXAI_LOCATION=us-central1

headroom proxy --backend vertex_ai --region us-central1
```

Note:

If VERTEXAI_PROJECT is unset, requests do not fail loudly — they can silently
resolve against your Application Default Credentials' default quota project,
billing a different GCP project than you intended. Set it explicitly even if
GOOGLE_CLOUD_PROJECT is already exported.

Backend name aliases. vertex_ai, vertex, google-vertex, googlevertex,
litellm-vertex, and litellm-vertex_ai are all normalized to the same
LiteLLM-backed vertex_ai backend — CLI help text and older docs use these
spellings interchangeably.

Running Claude Code against Claude models on Vertex? See
[Claude Code on Vertex AI](https://github.com/docs/claude-code-vertex) for the recommended
native Vertex-mode flow that reuses Claude Code's own GCP auth.

## Google Vertex AI (cont. 1)

Not the same as the LiteLLM callback

--backend vertex_ai runs Headroom as a proxy that itself calls Vertex via
LiteLLM. The [LiteLLM integration page](https://github.com/docs/litellm) documents the inverse:
adding Headroom as a compression callback inside your own LiteLLM app. Despite
the shared name, they are different mechanisms.

## Native Vertex passthrough routes

Separately from --backend vertex_ai, the proxy always registers routes that
mirror Vertex's native REST shape verbatim — no backend flag needed:

```text
/{api_version}/projects/{project}/locations/{location}/publishers/{publisher}/models/{model}:generateContent
/{api_version}/projects/{project}/locations/{location}/publishers/{publisher}/models/{model}:streamGenerateContent
/{api_version}/projects/{project}/locations/{location}/publishers/{publisher}/models/{model}:countTokens
/{api_version}/projects/{project}/locations/{location}/publishers/{publisher}/models/{model}:rawPredict
/{api_version}/projects/{project}/locations/{location}/publishers/{publisher}/models/{model}:streamRawPredict
```

Requests with publisher=google (Gemini models) go through Headroom's full
Gemini optimization handler; publisher=anthropic (Claude on Vertex) is
forwarded to Vertex directly, preserving your bearer token. Any client that
already speaks the native Vertex REST API can simply point its endpoint at the
proxy — this is the mechanism headroom wrap claude uses in
[Vertex mode](https://github.com/docs/claude-code-vertex).

Note:

These routes need neither --backend vertex_ai nor the [vertex] extra. Do
not combine the two: with the backend flag set, Claude publisher requests are
re-routed through LiteLLM, which derives the project, region and model from its
own configuration and ignores the ones in your URL — a request that works
without the flag can return a 404 for a model you never asked for.
