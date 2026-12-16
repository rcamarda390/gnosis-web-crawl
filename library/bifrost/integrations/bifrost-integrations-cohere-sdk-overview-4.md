---
title: "Overview: Rerank"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/cohere-sdk/overview.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Overview: Rerank."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-cohere-sdk-overview.md
  - by-subject/bifrost/integrations/bifrost-integrations-cohere-sdk-overview-3.md
  - by-subject/bifrost/integrations/bifrost-integrations-cohere-sdk-overview-5.md
---

# Overview

> Source: https://docs.getbifrost.ai/integrations/cohere-sdk/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Overview: Rerank.

## Rerank

/cohere/v2/rerank accepts string documents or object documents, top_n and max_tokens_per_doc, and returns Cohere's results[] with index and relevance_score. Map index back onto the documents you sent to recover the text. Cross-provider rerank (for example a vLLM or custom OpenAI-compatible reranker) is converted into the same shape.

> [tab] Python
>
> ```python theme={null}
> import cohere
>
> co = cohere.ClientV2(
>     base_url="http://localhost:8080/cohere",
>     api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
> )
>
> documents = [
>     "Paris is the capital and largest city of France.",
>     "Berlin is the capital of Germany.",
>     "The Eiffel Tower is in Paris.",
> ]
>
> response = co.rerank(
>     model="rerank-v3.5",
>     query="What is the capital of France?",
>     documents=documents,
>     top_n=2,
> )
>
> for result in response.results:
>     print(result.index, result.relevance_score, documents[result.index])
> ```

> [tab] JavaScript
>
> ```javascript theme={null}
> import { CohereClientV2 } from "cohere-ai";
>
> const cohere = new CohereClientV2({
>   baseUrl: "http://localhost:8080/cohere",
>   token: "<YOUR-BIFROST-VIRTUAL-KEY>", // Replace with your actual Bifrost virtual key.
> });
>
> const documents = [
>   "Paris is the capital and largest city of France.",
>   "Berlin is the capital of Germany.",
>   "The Eiffel Tower is in Paris.",
> ];
>
> const response = await cohere.rerank({
>   model: "rerank-v3.5",
>   query: "What is the capital of France?",
>   documents,
>   topN: 2,
> });
>
> for (const result of response.results) {
>   console.log(result.index, result.relevanceScore, documents[result.index]);
> }
> ```

See the [Reranking guide](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-reranking.md) for the provider-neutral /v1/rerank endpoint and the models that support it.

## Tokenize

/cohere/v1/tokenize takes model and text and maps to Bifrost's count-tokens operation. Cohere's native response (tokens, token_strings, meta) is returned only when the model is served by Cohere and raw responses are enabled (send_back_raw_response on the provider, or the x-bf-send-back-raw-response: true header, as in the streaming note above). In every other case, including Cohere models without raw responses, the response is Bifrost's count-tokens shape, which the SDK's typed tokenize() client does not parse.

```python theme={null}
# offline=False is required: the Python SDK defaults to offline=True and tokenizes
# locally with a downloaded tokenizer, never calling Bifrost at all.
response = co.tokenize(model="command-a-03-2025", text="Hello, world!", offline=False)
print(len(response.tokens))
```
