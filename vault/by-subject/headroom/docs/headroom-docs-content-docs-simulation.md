---
title: "Simulation"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/simulation.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Simulation."
relates_to: ["headroom-docs-content-docs-simulation-2"]
---

# Simulation

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/simulation.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Simulation.

Simulation mode lets you preview what Headroom would do to your messages without sending them to an LLM. This is useful for cost estimation, debugging compression behavior, and understanding where token waste comes from.

## Basic Usage

<Tabs groupId="lang" items={['TypeScript', 'Python']}>
<Tab value="TypeScript">
```ts twoslash
import { compress } from 'headroom-ai';

// compress() returns the same result structure —
// use it without sending to your LLM to simulate
const result = await compress(messages, { model: 'gpt-4o' });
console.log(`Would save: ${result.tokensSaved} tokens`);
console.log(`Compression ratio: ${(result.compressionRatio * 100).toFixed(1)}%`);
console.log(`Transforms: ${result.transformsApplied.join(', ')}`);
```
</Tab>
<Tab value="Python">
```python
plan = client.chat.completions.simulate(
    model="gpt-4o",
    messages=large_conversation,
)

print(f"Tokens before: {plan.tokens_before}")
print(f"Tokens after: {plan.tokens_after}")
print(f"Would save: {plan.tokens_saved} tokens ({plan.tokens_saved/plan.tokens_before*100:.1f}%)")
print(f"Transforms: {plan.transforms}")
```
</Tab>
</Tabs>

## Waste Signals

Simulation reports where token waste comes from in your messages:

```python
plan = client.chat.completions.simulate(
    model="gpt-4o",
    messages=messages,
)

waste = plan.waste_signals  # dict[str, int]
print(f"JSON bloat:     {waste['json_bloat']} tokens")
print(f"HTML noise:     {waste['html_noise']} tokens")
print(f"Whitespace:     {waste['whitespace']} tokens")
print(f"Dynamic dates:  {waste['dynamic_date']} tokens")
print(f"Repetition:     {waste['repetition']} tokens")
```

Waste signals help you understand which parts of your input are contributing the most unnecessary tokens.

## Block Breakdown

The parser breaks your conversation into blocks so you can see where tokens are concentrated:

```python
# Block types: system, user, assistant, tool_call, tool_result, rag
# The breakdown shows token counts per block type
```

| Block Kind | Description |
|-----------|-------------|
| `system` | System prompt instructions |
| `user` | User messages |
| `assistant` | Model responses |
| `tool_call` | Function call requests |
| `tool_result` | Tool output (largest source of waste) |
| `rag` | Retrieved document context |

## Cost Estimation

Run simulation on a representative sample of your workload to estimate savings before enabling `optimize` mode:

```python
import json

total_before = 0
total_after = 0

for messages in sample_conversations:
    plan = client.chat.completions.simulate(
        model="gpt-4o",
        messages=messages,
    )
    total_before += plan.tokens_before
    total_after += plan.tokens_after

savings_pct = (1 - total_after / total_before) * 100
print(f"Estimated savings: {savings_pct:.1f}%")
print(f"Tokens saved: {total_before - total_after:,}")
```

## Debugging Compression

Use simulation to understand why a particular conversation is or is not being compressed:

```python
plan = client.chat.completions.simulate(
    model="gpt-4o",
    messages=messages,
)

if plan.tokens_saved == 0:
    print("No compression applied. Possible reasons:")
    print("- Messages are too short (< 200 tokens per tool output)")
    print("- No tool outputs with compressible JSON arrays")
    print("- Content is already compact (code, grep results)")
else:
    print(f"Transforms applied: {plan.transforms}")
    # See the optimized messages
    print(json.dumps(plan.messages_optimized, indent=2))
```
