---
title: "Adding a new provider: Required Sections (cont. 2)"
category: contributing
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/contributing/adding-a-provider.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Adding a new provider: Required Sections (cont. 2)."
relates_to:
  - by-subject/bifrost/contributing/bifrost-contributing-adding-a-provider.md
  - by-subject/bifrost/contributing/bifrost-contributing-adding-a-provider-18.md
  - by-subject/bifrost/contributing/bifrost-contributing-adding-a-provider-20.md
---

# Adding a new provider

> Source: https://docs.getbifrost.ai/contributing/adding-a-provider.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Adding a new provider: Required Sections (cont. 2).

## Required Sections (cont. 2)

* Unsupported content types (images, audio, etc.)
* Parameter limitations
* Streaming restrictions
* Special handling required
* Breaking behavioral differences from OpenAI standard

#### 9. Warnings/Notes

Use special callouts for important information:

```markdown theme={null}
<Warning>
**Unsupported Operations**: [List operations], [List operations].
</Warning>

<Note>
[Provider] requires [special setup/configuration].
</Note>

<Tip>
[Helpful tip for using this provider effectively].
</Tip>
```

## Code Examples in Documentation

Include examples in both formats where applicable:

``````markdown theme={null}
&lt;Tabs&gt;
&lt;Tab title="Gateway"&gt;

`````bash
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "[provider]/[model]",
    "messages": [{"role": "user", "content": "Hello"}]
  }'
``````

\</Tab>
\<Tab title="Go SDK">

```go theme={null}
response, err := client.ChatCompletion(ctx, &schemas.BifrostChatRequest{
    Provider: schemas.ProviderName,
    Model:    "model-name",
    Input:    messages,
})
```

\</Tab>
\</Tabs>
