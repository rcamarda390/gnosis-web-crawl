---
title: "Governance: Complexity Router Configuration (cont. 1)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/governance.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Governance: Complexity Router Configuration (cont. 1)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-governance.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-governance-4.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-governance-6.md
---

# Governance

> Source: https://docs.getbifrost.ai/deployment-guides/helm/governance.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Governance: Complexity Router Configuration (cont. 1).

## Complexity Router Configuration (cont. 1)

```yaml theme={null}
bifrost:
  governance:
    complexityAnalyzerConfig:
      classifier: decision
      decision:
        provider: typesafe             # Optional: omit provider and model for typesafe/jev-latest
        model: jev-latest              # e.g. nimble-latest on a custom "nimble" provider
        previous_message_count: 1
        timeout: "1.5s"
        criteria:                      # Optional: omit to use the shipped tier guidance
          COMPLEX:
            definition: "Advanced expertise combined with substantial reasoning, design, or changes that must stay consistent across several components."
      session:
        enabled: true
      keywords:
        simple_keywords: ["fix the grammar in this sentence."]
        medium_keywords: ["apply a standard method to this technical question."]
        complex_keywords: ["design a solution under several competing constraints."]
```

decision.provider and decision.model are set together; omit both to use typesafe/jev-latest. decision.previous_message_count accepts 0 to 5 earlier user messages in addition to the current request. decision.min_confidence (0 to 1, default 0) is the confidence an answer must reach to publish its tier. Decision-model usage counts toward request cost and budgets.

decision.criteria optionally overrides the tier guidance the decision model classifies against. Its keys are SIMPLE, MEDIUM, and COMPLEX, each with an optional definition (max 500 characters), signals, and examples (each max 12 items of 300 characters). A supplied list replaces the whole default list, and anything omitted uses the shipped default. See [Tier guidance](https://docs.getbifrost.ai/features/routers.md#tier-guidance) for the defaults and how to write your own. To use the decision model after an inconclusive semantic result, keep the semantic configuration below, set semantic.fallback: decision, and optionally include the decision settings above.

For Semantic as the primary classifier:

## Complexity Router Configuration (cont. 2)

```yaml theme={null}
bifrost:
  governance:
    complexityAnalyzerConfig:
      semantic:
        provider: "openai"
        embedding_model: "text-embedding-3-small"
        timeout: "1.5s"
        min_similarity: 0
        message_history_count: 1
        count_toward_budgets: false
        vector_store: "embedded"
      session:
        enabled: true
      keywords:
        simple_keywords: ["what is a mutex?", "fix the grammar in this sentence."]
        medium_keywords: ["add api-key auth: hash the keys, reject revoked ones, and never log them."]
        complex_keywords: ["balance testing, prescribing rules, and staffing against rising resistant infections."]
```

session.enabled is optional and defaults to false for both classifiers. When enabled, an identified session retains its highest observed tier for 24 hours of inactivity; normally sequential turns can escalate while lower proposals keep the stored tier. Overlapping requests for the same session are best-effort and resolve by last writer wins. The lifetime is built in and is separate from provider prompt-cache TTLs.

> [!NOTE]
>
> In the default split mode, runtime UI and API edits are preserved while the matching Helm-rendered section is unchanged. When Helm changes a section, keyword lists are merged additively with stored runtime phrases (union with duplicates removed), and the semantic block is replaced as one unit. Use bifrost.sourceOfTruth: config.json only when Helm should replace stored config state. See [Source of Truth & Reconciliation](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-source-of-truth.md) for the full startup rules.

## Complexity Router Configuration (cont. 3)

> [!NOTE]
>
> Existing releases that still use code_keywords, technical_keywords, and reasoning_keywords remain valid during upgrade. Bifrost maps them into the three reference-phrase lists; new configurations should use the three-list shape shown above. Legacy tier_boundaries also remain accepted when present, but are optional and ignored by semantic routing.
