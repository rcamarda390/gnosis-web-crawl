---
title: "What is an integration?: Migration Strategies"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/what-is-an-integration.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use What is an integration?: Migration Strategies."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-what-is-an-integration.md
  - by-subject/bifrost/integrations/bifrost-integrations-what-is-an-integration-2.md
---

# What is an integration?

> Source: https://docs.getbifrost.ai/integrations/what-is-an-integration.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use What is an integration?: Migration Strategies.

## Migration Strategies

### Gradual Migration

1. Start with development - Test Bifrost in dev environment
2. Canary deployment - Route 5% of traffic through Bifrost
3. Feature-by-feature - Migrate specific endpoints gradually
4. Full migration - Switch all traffic to Bifrost

### Blue-Green Migration

```python theme={null}
import os
import random

# Route traffic based on feature flag
def get_base_url(provider: str) -> str:
    if os.getenv("USE_BIFROST", "false") == "true":
        return f"http://bifrost:8080/{provider}"
    else:
        return f"https://api.{provider}.com"

# Gradual rollout
def should_use_bifrost() -> bool:
    rollout_percentage = int(os.getenv("BIFROST_ROLLOUT", "0"))
    return random.randint(1, 100) <= rollout_percentage
```

### Feature Flag Integration

```python theme={null}
# Using feature flags for safe migration
import openai
from feature_flags import get_flag

def create_client():
    if get_flag("use_bifrost_openai"):
        base_url = "http://bifrost:8080/openai"
    else:
        base_url = "https://api.openai.com"

    return openai.OpenAI(
        base_url=base_url,
        api_key=os.getenv("OPENAI_API_KEY")
    )
```

## Next Steps

* [HTTP Transport Overview](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-setting-up.md) - Main HTTP transport guide
* [Endpoints](https://docs.getbifrost.ai/openapi/openapi.json) - Complete API reference
* [Configuration](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration.md) - Provider setup and config
