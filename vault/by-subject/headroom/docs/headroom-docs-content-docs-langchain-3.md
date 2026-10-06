---
title: "LangChain & LangGraph: Streaming"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/langchain.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use LangChain & LangGraph: Streaming."
relates_to: ["headroom-docs-content-docs-langchain", "headroom-docs-content-docs-langchain-2"]
---

# LangChain & LangGraph

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/langchain.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use LangChain & LangGraph: Streaming.

## Streaming

```python
for chunk in llm.stream("Tell me a story"):
    print(chunk.content, end="", flush=True)

response = await llm.ainvoke("Hello!")

async for chunk in llm.astream("Tell me a story"):
    print(chunk.content, end="", flush=True)
```

## Configuration

```python
from headroom import HeadroomConfig, HeadroomMode
from headroom.integrations import HeadroomChatModel
from langchain_openai import ChatOpenAI

config = HeadroomConfig(default_mode=HeadroomMode.OPTIMIZE)

llm = HeadroomChatModel(ChatOpenAI(model="gpt-4o"), config=config)
```

## Migrating from LangChain 0.x

| Removed in LangChain 1.0 | Use instead | Package |
|---|---|---|
| `langchain.memory.ConversationBufferMemory` | `RunnableWithMessageHistory`, or a LangGraph checkpointer | `langchain-core` |
| `langchain_community.chat_message_histories.ChatMessageHistory` | `langchain_core.chat_history.InMemoryChatMessageHistory` | `langchain-core` |
| `langchain.retrievers.ContextualCompressionRetriever` | same class, moved | `langchain-classic` |
| `langchain.agents.create_openai_tools_agent` + `AgentExecutor` | `langchain.agents.create_agent` | `langchain` |
| `langgraph.prebuilt.create_react_agent` | `langchain.agents.create_agent` (the old name still works, deprecated in LangGraph 1.0) | `langchain` |
| `langchain_community.vectorstores.*` | provider packages, or `langchain_core.vectorstores.InMemoryVectorStore` for tests | varies |

Headroom's own API did not change across the LangChain 1.0 boundary. `HeadroomChatModel`, `HeadroomChatMessageHistory`, `HeadroomDocumentCompressor` and `wrap_tools_with_headroom` take the same arguments they always did.
