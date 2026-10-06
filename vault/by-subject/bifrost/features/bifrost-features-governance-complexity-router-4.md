---
title: "Complexity Router: LLM fallback classifier (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/complexity-router.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Complexity Router: LLM fallback classifier (cont. 1)."
relates_to: ["bifrost-features-governance-complexity-router", "bifrost-features-governance-complexity-router-3", "bifrost-features-governance-complexity-router-5"]
---

# Complexity Router

> Source: https://docs.getbifrost.ai/features/governance/complexity-router.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Complexity Router: LLM fallback classifier (cont. 1).

## LLM fallback classifier (cont. 1)

<Note>
  An LLM-classified turn carries no similarity score. A chat completion has no equivalent of embedding-distance, and a synthetic one would invite comparisons against thresholds tuned for your vector backend. `complexity_score` is therefore absent on rows where `complexity_mechanism` is `llm`. See [Observability](#observability).
</Note>

***

## Configuration

Semantic classification requires an embedding provider and model. The provider must have an enabled key in **Model Providers**. The UI warns you if the saved provider has no usable key.

<Tabs group="complexity-config">
  <Tab title="Web UI">
    <img src="https://mintcdn.com/bifrost/vJN-sHacw091epJc/media/ui-complexity-router-embedding-configuration.png?fit=max&auto=format&n=vJN-sHacw091epJc&q=85&s=8be00da8b7c25553c7003716a1d3a031" alt="Embedding configuration" width="3836" height="1906" data-path="media/ui-complexity-router-embedding-configuration.png" />

    Navigate to **Complexity Router** in the sidebar.

## Configuration (cont. 1)

    * **Phrase to Tier Mapping**: add a phrase by typing it and pressing **Enter** in a tier's input; remove one with the × on its chip. Counts are shown per tier.
    * **Session-aware routing**: retain the highest tier reached by each identified session for 24 hours of inactivity. The toggle is off by default and requires the semantic classifier.
    * **Edit embedding configuration**: opens the embedding sheet (provider, model, similarity floor, history window, timeout, budgets, and phrase storage: **Embedded** keeps phrase vectors in Bifrost's own memory; **Vector Store** keeps them in the configured vector store so they survive restarts, falling back to Embedded when none is available). Setting **When no phrase matches confidently** to **LLM classifier** reveals a **Fallback classifier** section further down the same sheet: provider, model, timeout, history window, and budgets for the fallback model. Setting it back to **None** hides that section again; its settings are preserved either way.
    * When the fallback is on, a **Fallback Classification Prompt** section appears on the main page below the phrase lists, with a **Reset to default** button. The model itself is configured in the embedding sheet; only the prompt text lives here, since it needs room to iterate.
    * The **Classifier status** badge in the header shows whether the classifier is ready to serve (see [Classifier status and warmup](#classifier-status-and-warmup)).
  </Tab>

  <Tab title="API">
    <Info>The `/api/routing/*` endpoints are available in **Bifrost v2.0.0 and above**. On earlier versions use the `/api/governance/*` paths.</Info>
