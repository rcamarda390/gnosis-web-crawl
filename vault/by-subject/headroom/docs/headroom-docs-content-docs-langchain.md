---
title: "LangChain & LangGraph"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/langchain.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use LangChain & LangGraph."
relates_to: ["headroom-docs-content-docs-langchain-2"]
---

# LangChain & LangGraph

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/langchain.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use LangChain & LangGraph.

Headroom plugs into LangChain at four points: the chat model, tool output, retrieved documents, and conversation history. In LangGraph it also works as a graph node, compressing `ToolMessage` content between the tool step and the agent step.

## Install

```bash
pip install "headroom-ai[langchain]"    # langchain-core + langchain-openai
pip install "headroom-ai[langgraph]"    # the above, plus langgraph
```

Provider packages are separate, as they are in LangChain itself:

```bash
pip install langchain-anthropic         # ChatAnthropic
pip install langchain                   # create_agent, init_chat_model
pip install langchain-classic           # ContextualCompressionRetriever
```

<Callout type="warn">
LangChain 1.0 removed several modules that older Headroom docs referenced. `langchain.memory` and `langchain.retrievers` no longer exist, and `create_openai_tools_agent` and `AgentExecutor` are gone from `langchain.agents`. The [migration table](#migrating-from-langchain-0x) at the bottom of this page maps each one to its replacement. Verified against langchain-core 1.6.1, langchain 1.3.18 and langgraph 1.2.11.
</Callout>

## Chat model

`HeadroomChatModel` wraps any LangChain chat model. Messages are compressed on the way out; everything else about the model is unchanged.

```python
from langchain_openai import ChatOpenAI
from headroom.integrations import HeadroomChatModel

llm = HeadroomChatModel(ChatOpenAI(model="gpt-4o"))

response = llm.invoke("Hello!")

print(llm.get_savings_summary())
# {'total_requests': 1, 'total_tokens_saved': 0, 'average_savings_percent': 0.0,
#  'total_tokens_before': 9, 'total_tokens_after': 9}
```

Short prompts compress to nothing, which is the intended behaviour — savings appear once tool output and history are in the context.

Any provider works:

```python
from langchain_anthropic import ChatAnthropic
from headroom.integrations import HeadroomChatModel

llm = HeadroomChatModel(ChatAnthropic(model="claude-sonnet-4-20250514"))
```

Tool binding is forwarded to the underlying model, so `llm.bind_tools(...)` and the agent runtimes built on it behave the same as the unwrapped model.

## Agents

`wrap_tools_with_headroom` compresses tool output before it re-enters the agent's context. The wrapped tool keeps the original argument schema, so the model sees the same parameters.

```python
import json
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from headroom.integrations import HeadroomChatModel, wrap_tools_with_headroom

@tool
def query_database(query: str) -> str:
    """Query the users database. Returns JSON rows."""
    return json.dumps({"results": [...], "total": 300})

llm = HeadroomChatModel(ChatOpenAI(model="gpt-4o-mini"))
tools = wrap_tools_with_headroom([query_database], min_chars_to_compress=1000)

agent = create_agent(llm, tools)
result = agent.invoke({
    "messages": [("user", "How many users signed up last week?")]
})
```

`create_agent` comes from the `langchain` package. LangGraph's `create_react_agent` still works and is a drop-in substitute, but it is deprecated as of LangGraph 1.0 and slated for removal in 2.0.

Per-tool metrics are collected globally:

```python
from headroom.integrations import get_tool_metrics

print(get_tool_metrics().get_summary())
# {'total_invocations': 1, 'total_compressions': 1, 'total_chars_saved': 4202,
#  'average_compression_ratio': 0.901,
#  'by_tool': {'query_database': {'invocations': 1, 'compressions': 1, 'chars_saved': 4202}}}
```

Async agents work too — the wrapped tool exposes a coroutine, so `await agent.ainvoke(...)` compresses on the async path as well.
