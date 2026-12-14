---
title: "Complexity Router: Configuration (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/complexity-router.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Complexity Router: Configuration (cont. 1)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-complexity-router.md
  - by-subject/bifrost/features/bifrost-features-complexity-router-3.md
---

# Complexity Router

> Source: https://docs.getbifrost.ai/features/complexity-router.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Complexity Router: Configuration (cont. 1).

## Configuration (cont. 1)

> [tab] Web UI
>
> Navigate to Models > Complexity Router. On Classifier, choose Decision model, Semantic, or LLM classifier, then select Next. Switching later keeps the other classifier's saved settings.
>
> Complexity Router classifier step with Decision model selected and Semantic as the alternative
>
> Decision model configuration
>
> Decision model configuration step showing the definition, signals, and examples editors for the Simple, Medium, and Complex tiers
>
> * Tier guidance: each tier's card shows its definition, Signals, and Examples, pre-filled with the defaults. Use the pencil icon to edit a definition; type and press Enter to add an entry, or × to remove one. A reset icon appears beside a changed field and restores it.
> * Restore defaults (footer) resets all three tiers.
> * Edit model configuration (header) opens Model configuration: the provider and decision model, Max messages to send (previous_message_count), Classification timeout (ms), and Confidence threshold (min_confidence). If the provider is missing, failing, or has no enabled key, a warning links to the fix and Save stays disabled.
>
> Semantic configuration
>
> Semantic configuration step showing 150 reference phrases across Simple, Medium, and Complex, session-aware routing, and Fallback Tier Guidance
>
> * Phrase to Tier Mapping: edit each tier's reference phrases. Restore defaults (footer) restores the 150 shipped phrases.
> * Edit embedding configuration opens provider, model, similarity floor, history, timeout, budgets, and phrase storage. The Classifier ready badge shows warmup state.
> * When no phrase matches confidently (same sheet): choose Decision model or LLM classifier to set up a fallback. None keeps the saved fallback settings for later.
> * Fallback Tier Guidance (main page, decision-model fallback): the same tier guidance as above. Reset all restores the defaults.
> * Fallback Classification Prompt (main page, LLM fallback): Reset to default restores the shipped prompt.

## Configuration (cont. 2)

>
> Complexity Router embedding configuration panel showing provider, model, similarity threshold, timeout, storage, and a decision model fallback on Cloudflare clef-flash
>
> Both classifiers
>
> * Session-aware routing: retains the highest tier reached by each identified session for 24 hours of inactivity. The toggle is off by default.
