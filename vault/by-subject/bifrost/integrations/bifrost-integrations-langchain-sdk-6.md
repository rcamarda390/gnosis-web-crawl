---
title: "Langchain SDK: Embeddings"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/langchain-sdk.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Langchain SDK: Embeddings."
relates_to: ["bifrost-integrations-langchain-sdk", "bifrost-integrations-langchain-sdk-5", "bifrost-integrations-langchain-sdk-7"]
---

# Langchain SDK

> Source: https://docs.getbifrost.ai/integrations/langchain-sdk.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Langchain SDK: Embeddings.

## Embeddings

LangChain's `OpenAIEmbeddings` class can be used to generate embeddings through Bifrost:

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

<Warning>
  **Provider Compatibility Limitation:** LangChain's `OpenAIEmbeddings` class converts text to int array before sending to the API. While OpenAI's API supports both text strings and int arrays as input, other providers like Cohere, Bedrock, and Gemini only accept text strings.

  **This means `OpenAIEmbeddings` only works reliably with OpenAI embedding models.** Using it with other providers (e.g., `model="cohere/embed-v4.0"`) will fail because those providers cannot process int array inputs.
</Warning>

## Cross-Provider Embeddings

For embedding models from other providers (Cohere, Bedrock, Gemini, etc.), you can use `GoogleGenerativeAIEmbeddings` from the `langchain_google_genai` package. This module sends text strings directly and works across multiple providers:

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

***

## Reranking

| Class | Package | Dialect | Model string |
| - | - | - | - |
| `CohereRerank` | `langchain-cohere` | `/langchain/v2/rerank` | `cohere/rerank-v3.5` |
| `BedrockRerank` | `langchain-aws` | Bedrock Agent Runtime `Rerank` | `bedrock/cohere.rerank-v3-5:0` |

## CohereRerank

```python theme={null}
from langchain_cohere import CohereRerank
from langchain_core.documents import Document

cohere_compressor = CohereRerank(
    base_url="http://localhost:8080/langchain",
    cohere_api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
    model="cohere/rerank-v3.5",
    top_n=2,
)

documents = [
    Document(page_content="Paris is the capital and largest city of France."),
    Document(page_content="Berlin is the capital of Germany."),
    Document(page_content="The Eiffel Tower is a landmark in Paris."),
]

compressed = cohere_compressor.compress_documents(documents, "What is the capital of France?")
for document in compressed:
    print(document.metadata["relevance_score"], document.page_content)
```
