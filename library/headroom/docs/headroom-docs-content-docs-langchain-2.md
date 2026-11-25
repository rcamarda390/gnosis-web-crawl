---
title: "LangChain & LangGraph: LangGraph compression node"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/langchain.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use LangChain & LangGraph: LangGraph compression node."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-langchain.md
  - by-subject/headroom/docs/headroom-docs-content-docs-langchain-3.md
---

# LangChain & LangGraph

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/langchain.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-11-25 · Task: Use LangChain & LangGraph: LangGraph compression node.

## LangGraph compression node

Wrapping tools and compressing in the graph are not equivalent, and the difference is large. On the same 300-row JSON result:

| Path | Result | Saved |
|---|---:|---:|
| wrap_tools_with_headroom | 38,395 chars | 10% |
| create_compress_tool_messages_node | 18,390 chars | 57% |

The tool wrapper routes through the MCP compressor, which deliberately keeps its output parseable as JSON for downstream tool consumers. That rules out the schema-hoisting rewrite — the one that turns 300 repeated objects into a single schema line plus CSV rows — so on an array of similar records it mostly removes whitespace. The graph node has no such constraint, because the value only has to be read by the model.

Use the graph node when the output is going to the model and nothing else parses it. Use tool wrapping when something downstream still needs JSON.

```python
from langgraph.graph import StateGraph, MessagesState, START, END
from headroom.integrations.langchain import create_compress_tool_messages_node

graph = StateGraph(MessagesState)
graph.add_node("agent", agent_node)
graph.add_node("tools", tools_node)
graph.add_node("compress", create_compress_tool_messages_node(
    min_tokens_to_compress=100,
))

graph.add_edge(START, "agent")
graph.add_edge("tools", "compress")
graph.add_edge("compress", "agent")

app = graph.compile()
```

On a 300-row JSON tool result — 42,597 characters — the node returns 18,390, a 57% reduction, with tool_call_id preserved so the graph stays valid.

To call it directly rather than as a node:

```python
from headroom.integrations.langchain import compress_tool_messages

result = compress_tool_messages(state["messages"], min_tokens_to_compress=100)

result.messages            # the rewritten message list
result.messages_compressed # 1
result.total_tokens_saved  # 6052
```

Messages below the threshold are returned unchanged.

## Memory

HeadroomChatMessageHistory wraps any BaseChatMessageHistory and compresses older turns once the history crosses a token budget.

```python
from langchain_core.chat_history import InMemoryChatMessageHistory
from headroom.integrations import HeadroomChatMessageHistory

history = HeadroomChatMessageHistory(
    InMemoryChatMessageHistory(),
    compress_threshold_tokens=4000,   # start compressing above 4K tokens
    keep_recent_turns=5,              # never touch the last 5 turns
)

history.add_user_message("...")
history.add_ai_message("...")

print(history.get_compression_stats())
# {'compression_count': 0, 'total_tokens_saved': 0,
#  'threshold_tokens': 4000, 'keep_recent_turns': 5}
```

Use it anywhere a chat history is accepted:

```python
from langchain_core.runnables.history import RunnableWithMessageHistory

chain = RunnableWithMessageHistory(llm, lambda session_id: history)
```

ConversationBufferMemory was removed in LangChain 1.0. RunnableWithMessageHistory, or a LangGraph checkpointer, replaces it.

## Retriever

HeadroomDocumentCompressor scores retrieved documents against the query and keeps the best. Retrieve widely for recall, then narrow for precision.

```python
from headroom.integrations import HeadroomDocumentCompressor

compressor = HeadroomDocumentCompressor(
    max_documents=10,
    min_relevance=0.3,
    prefer_diverse=True,   # MMR-style diversity
)

docs = compressor.compress_documents(retrieved_docs, "What is Python?")
```

It is a real langchain_core.documents.compressor.BaseDocumentCompressor, so it also drops into the classic retriever pattern:

```python
from langchain_classic.retrievers import ContextualCompressionRetriever

retriever = ContextualCompressionRetriever(
    base_compressor=compressor,
    base_retriever=vectorstore.as_retriever(search_kwargs={"k": 50}),
)

docs = retriever.invoke("What is Python?")   # retrieves 50, returns 10
```

ContextualCompressionRetriever moved out of langchain.retrievers in 1.0 and now ships in langchain-classic.

## Streaming

```python
for chunk in llm.stream("Tell me a story"):
    print(chunk.content, end="", flush=True)

response = await llm.ainvoke("Hello!")

async for chunk in llm.astream("Tell me a story"):
    print(chunk.content, end="", flush=True)
```
