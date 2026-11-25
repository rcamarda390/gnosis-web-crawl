---
title: "Langchain SDK: Google/Vertex AI Models"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/langchain-sdk.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Langchain SDK: Google/Vertex AI Models."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-langchain-sdk.md
  - by-subject/bifrost/integrations/bifrost-integrations-langchain-sdk-4.md
  - by-subject/bifrost/integrations/bifrost-integrations-langchain-sdk-6.md
---

# Langchain SDK

> Source: https://docs.getbifrost.ai/integrations/langchain-sdk.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Langchain SDK: Google/Vertex AI Models.

## Google/Vertex AI Models

For Google Gemini 2.5 models (Pro, Flash) and Gemini 3, use ChatGoogleGenerativeAI with the thinking_budget parameter:

> [tab] Python
>
> ```python theme={null}
> from langchain_google_genai import ChatGoogleGenerativeAI
> from langchain_core.messages import HumanMessage
>
> # Gemini with thinking budget control
> llm = ChatGoogleGenerativeAI(
>     model="gemini/gemini-2.5-flash",  # or "vertex/gemini-2.5-flash"
>     base_url="http://localhost:8080/langchain",
>     api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
>     max_tokens=4000,
>     thinking_budget=1024,    # 0=disable, -1=dynamic, >0=constrained token budget
>     include_thoughts=True,   # Include reasoning in response
> )
>
> response = llm.invoke([HumanMessage(content="Reason through this problem...")])
> ```

> [!WARNING]
>
> Experimental Module: ChatGoogleGenerativeAI is a recently released module that deprecates ChatVertexAI. It may have some issues or breaking changes. If you encounter problems, you can use ChatAnthropic with model="gemini/..." or model="vertex/..." as an alternative, which provides stable access to Gemini and Vertex AI models through Bifrost.

## Embeddings

LangChain's OpenAIEmbeddings class can be used to generate embeddings through Bifrost:

```python theme={null}
from langchain_openai import OpenAIEmbeddings

# Create embeddings instance
embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small",
    base_url="http://localhost:8080/langchain",
    api_key="<YOUR-BIFROST-VIRTUAL-KEY>"  # Replace with your actual Bifrost virtual key.
)

# Embed a single query
query_embedding = embeddings.embed_query("What is machine learning?")

# Embed multiple documents
doc_embeddings = embeddings.embed_documents([
    "Machine learning is a subset of AI",
    "Deep learning uses neural networks",
    "NLP helps computers understand text"
])
```

> [!WARNING]
>
> Provider Compatibility Limitation: LangChain's OpenAIEmbeddings class converts text to int array before sending to the API. While OpenAI's API supports both text strings and int arrays as input, other providers like Cohere, Bedrock, and Gemini only accept text strings.
>
> This means OpenAIEmbeddings only works reliably with OpenAI embedding models. Using it with other providers (e.g., model="cohere/embed-v4.0") will fail because those providers cannot process int array inputs.

## Cross-Provider Embeddings

For embedding models from other providers (Cohere, Bedrock, Gemini, etc.), you can use GoogleGenerativeAIEmbeddings from the langchain_google_genai package. This module sends text strings directly and works across multiple providers:

```python theme={null}
from langchain_google_genai import GoogleGenerativeAIEmbeddings

# Works with any provider's embedding models
embeddings = GoogleGenerativeAIEmbeddings(
    model="cohere/cohere-embed-v4.0",  # or bedrock/..., gemini/..., etc.
    base_url="http://localhost:8080/langchain",
    api_key="<YOUR-BIFROST-VIRTUAL-KEY>"  # Replace with your actual Bifrost virtual key.
)

query_embedding = embeddings.embed_query("What is machine learning?")
doc_embeddings = embeddings.embed_documents([
    "Machine learning is a subset of AI",
    "Deep learning uses neural networks"
])
```

## Reranking

| Class | Package | Dialect | Model string |
| - | - | - | - |
| CohereRerank | langchain-cohere | /langchain/v2/rerank | cohere/rerank-v3.5 |
| BedrockRerank | langchain-aws | Bedrock Agent Runtime Rerank | bedrock/cohere.rerank-v3-5:0 |
