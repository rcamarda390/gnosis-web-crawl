---
title: "Simulation: Comparing Configurations"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/simulation.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Simulation: Comparing Configurations."
relates_to: ["headroom-docs-content-docs-simulation"]
---

# Simulation

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/simulation.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Simulation: Comparing Configurations.

## Comparing Configurations

Test different configurations to find the best settings for your workload:

```python
from headroom import HeadroomClient, HeadroomConfig, OpenAIProvider
from headroom.transforms import SmartCrusherConfig

configs = [
    SmartCrusherConfig(max_items_after_crush=10),
    SmartCrusherConfig(max_items_after_crush=25),
    SmartCrusherConfig(max_items_after_crush=50),
]

for smart_crusher_config in configs:
    client = HeadroomClient(
        original_client=OpenAI(),
        provider=OpenAIProvider(),
        config=HeadroomConfig(smart_crusher=smart_crusher_config),
    )
    plan = client.chat.completions.simulate(model="gpt-4o", messages=messages)
    print(f"max_items={smart_crusher_config.max_items_after_crush}: "
          f"{plan.tokens_saved} tokens saved ({plan.tokens_saved/plan.tokens_before*100:.1f}%)")
```

<Callout type="info" title="No API call">
Simulation never calls the LLM API. It runs the full transform pipeline locally and returns the results, so there is no cost and no latency from the provider.
</Callout>
