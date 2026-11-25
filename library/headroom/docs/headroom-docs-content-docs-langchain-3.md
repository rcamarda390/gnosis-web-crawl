---
title: "LangChain & LangGraph: Configuration"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/langchain.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use LangChain & LangGraph: Configuration."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-langchain.md
  - by-subject/headroom/docs/headroom-docs-content-docs-langchain-2.md
---

# LangChain & LangGraph

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/langchain.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-11-25 · Task: Use LangChain & LangGraph: Configuration.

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
| langchain.memory.ConversationBufferMemory | RunnableWithMessageHistory, or a LangGraph checkpointer | langchain-core |
| langchain_community.chat_message_histories.ChatMessageHistory | langchain_core.chat_history.InMemoryChatMessageHistory | langchain-core |
| langchain.retrievers.ContextualCompressionRetriever | same class, moved | langchain-classic |
| langchain.agents.create_openai_tools_agent + AgentExecutor | langchain.agents.create_agent | langchain |
| langgraph.prebuilt.create_react_agent | langchain.agents.create_agent (the old name still works, deprecated in LangGraph 1.0) | langchain |
| langchain_community.vectorstores.* | provider packages, or langchain_core.vectorstores.InMemoryVectorStore for tests | varies |

Headroom's own API did not change across the LangChain 1.0 boundary. HeadroomChatModel, HeadroomChatMessageHistory, HeadroomDocumentCompressor and wrap_tools_with_headroom take the same arguments they always did.
