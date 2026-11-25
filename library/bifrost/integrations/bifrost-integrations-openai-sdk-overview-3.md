---
title: "Overview: Chat Completions (cont. 1)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/openai-sdk/overview.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Overview: Chat Completions (cont. 1)."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-openai-sdk-overview.md
  - by-subject/bifrost/integrations/bifrost-integrations-openai-sdk-overview-2.md
  - by-subject/bifrost/integrations/bifrost-integrations-openai-sdk-overview-4.md
---

# Overview

> Source: https://docs.getbifrost.ai/integrations/openai-sdk/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Overview: Chat Completions (cont. 1).

## Chat Completions (cont. 1)

> [tab] JavaScript
>
> ```javascript theme={null}
> import OpenAI from "openai";
>
> const openai = new OpenAI({
>   baseURL: "http://localhost:8080/openai",
>   apiKey: "<YOUR-BIFROST-VIRTUAL-KEY>", // Replace with your actual Bifrost virtual key.
> });
>
> // Submit async request
> const initial = await openai.chat.completions.create(
>   {
>     model: "openai/gpt-4o-mini",
>     messages: [{ role: "user", content: "Tell me a short story." }],
>   },
>   { headers: { "x-bf-async": "true" } }
> );
>
> // If choices are present, the request completed synchronously
> if (initial.choices?.length > 0) {
>   console.log(initial.choices[0].message.content);
> } else {
>   // Poll until completed
>   while (true) {
>     await new Promise((r) => setTimeout(r, 2000));
>     const poll = await openai.chat.completions.create(
>       {
>         model: "openai/gpt-4o-mini",
>         messages: [{ role: "user", content: "Tell me a short story." }],
>       },
>       { headers: { "x-bf-async-id": initial.id } }
>     );
>     if (poll.choices?.length > 0) {
>       console.log(poll.choices[0].message.content);
>       break;
>     }
>   }
> }
> ```

## Responses API

> [tab] Python
>
> ```python theme={null}
> import openai
> import time
>
> client = openai.OpenAI(
>     base_url="http://localhost:8080/openai",
>     api_key="<YOUR-BIFROST-VIRTUAL-KEY>"  # Replace with your actual Bifrost virtual key.
> )
>
> # Submit async request
> initial = client.responses.create(
>     model="openai/gpt-4o-mini",
>     input="Tell me a short story.",
>     extra_headers={"x-bf-async": "true"}
> )
>
> # If status is "completed", the request completed synchronously
> if initial.status == "completed":
>     print(initial.output_text)
> else:
>     # Poll until completed
>     while True:
>         time.sleep(2)
>         poll = client.responses.create(
>             model="openai/gpt-4o-mini",
>             input="Tell me a short story.",
>             extra_headers={"x-bf-async-id": initial.id}
>         )
>         if poll.status == "completed":
>             print(poll.output_text)
>             break
> ```

> [tab] JavaScript
>
> ```javascript theme={null}
> import OpenAI from "openai";
>
> const openai = new OpenAI({
>   baseURL: "http://localhost:8080/openai",
>   apiKey: "<YOUR-BIFROST-VIRTUAL-KEY>", // Replace with your actual Bifrost virtual key.
> });
>
> // Submit async request
> const initial = await openai.responses.create(
>   { model: "openai/gpt-4o-mini", input: "Tell me a short story." },
>   { headers: { "x-bf-async": "true" } }
> );
>
> // If status is "completed", the request completed synchronously
> if (initial.status === "completed") {
>   console.log(initial.output_text);
> } else {
>   // Poll until completed
>   while (true) {
>     await new Promise((r) => setTimeout(r, 2000));
>     const poll = await openai.responses.create(
>       { model: "openai/gpt-4o-mini", input: "Tell me a short story." },
>       { headers: { "x-bf-async-id": initial.id } }
>     );
>     if (poll.status === "completed") {
>       console.log(poll.output_text);
>       break;
>     }
>   }
> }
> ```

## Async Headers

| Header | Description |
| - | - |
| x-bf-async: true | Submit the request as an async job. Returns immediately with a job ID. |
| x-bf-async-id: <job-id> | Poll for results of a previously submitted async job. |
| x-bf-async-job-result-ttl: <seconds> | Override the default result TTL (default: 3600s). |
