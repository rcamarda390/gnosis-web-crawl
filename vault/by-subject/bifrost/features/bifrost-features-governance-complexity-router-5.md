---
title: "Complexity Router: Configuration (cont. 2)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/complexity-router.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Complexity Router: Configuration (cont. 2)."
relates_to: ["bifrost-features-governance-complexity-router", "bifrost-features-governance-complexity-router-4", "bifrost-features-governance-complexity-router-6"]
---

# Complexity Router

> Source: https://docs.getbifrost.ai/features/governance/complexity-router.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Complexity Router: Configuration (cont. 2).

## Configuration (cont. 2)

    ```bash theme={null}
    # Get current configuration
    curl http://localhost:8080/api/routing/complexity-analyzer-config

    # Update embedding configuration and reference phrases
    curl -X PUT http://localhost:8080/api/routing/complexity-analyzer-config \
      -H "Content-Type: application/json" \
      -d '{
        "semantic": {
          "provider": "openai",
          "embedding_model": "text-embedding-3-small",
          "timeout": "1.5s",
          "min_similarity": 0,
          "message_history_count": 1,
          "count_toward_budgets": false,
          "vector_store": "embedded",
          "fallback": "none"
        },
        "session": {
          "enabled": true
        },
        "keywords": {
          "simple_keywords": ["what is a mutex?", "fix the grammar in this sentence."],
          "medium_keywords": ["add api-key auth: hash the keys, reject revoked ones, and never log them."],
          "complex_keywords": ["balance testing, prescribing rules, and staffing against rising resistant infections."]
        }
      }'

    # Enable the LLM fallback classifier: set semantic.fallback to "llm" and add an llm block
    curl -X PUT http://localhost:8080/api/routing/complexity-analyzer-config \
      -H "Content-Type: application/json" \
      -d '{
        "semantic": {
          "provider": "openai",
          "embedding_model": "text-embedding-3-small",
          "fallback": "llm"
        },
        "llm": {
          "provider": "openai",
          "model": "gpt-4o-mini",
          "timeout": "4s",
          "message_history_count": 1,
          "count_toward_budgets": false
        },
        "keywords": {
          "simple_keywords": ["what is a mutex?", "fix the grammar in this sentence."],
          "medium_keywords": ["add api-key auth: hash the keys, reject revoked ones, and never log them."],
          "complex_keywords": ["balance testing, prescribing rules, and staffing against rising resistant infections."]
        }
      }'

    # Check classifier status (always includes llm readiness and the default prompt)
    curl http://localhost:8080/api/routing/complexity-analyzer-status

    # Restore built-in reference phrases (embedding configuration is preserved)
    curl -X POST http://localhost:8080/api/routing/complexity-analyzer-config/reset
    ```

## Configuration (cont. 3)

    Reference-phrase lists are stored in the existing `keywords` fields (`simple_keywords`, `medium_keywords`, `complex_keywords`). They now hold whole example phrases rather than scoring keywords.
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "governance": {
        "complexity_analyzer_config": {
          "semantic": {
            "provider": "openai",
            "embedding_model": "text-embedding-3-small",
            "timeout": "1.5s",
            "min_similarity": 0,
            "message_history_count": 1,
            "count_toward_budgets": false,
            "vector_store": "embedded",
            "fallback": "llm"
          },
          "llm": {
            "provider": "openai",
            "model": "gpt-4o-mini",
            "timeout": "4s",
            "prompt": "",
            "message_history_count": 1,
            "count_toward_budgets": false
          },
          "session": {
            "enabled": true
          },
          "keywords": {
            "simple_keywords": ["what is a mutex?", "fix the grammar in this sentence."],
            "medium_keywords": ["add api-key auth: hash the keys, reject revoked ones, and never log them."],
            "complex_keywords": ["balance testing, prescribing rules, and staffing against rising resistant infections."]
          }
        }
      }
    }
    ```
