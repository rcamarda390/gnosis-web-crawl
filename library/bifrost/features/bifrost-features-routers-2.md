---
title: "Routers: Configuration"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/routers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routers: Configuration."
relates_to:
  - by-subject/bifrost/features/bifrost-features-routers.md
  - by-subject/bifrost/features/bifrost-features-routers-3.md
---

# Routers

> Source: https://docs.getbifrost.ai/features/routers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routers: Configuration.

## Configuration

> [tab] Web UI
>
> Go to Models > Routers and select New router. The wizard has three steps:
>
> 1. General: the router's name and an optional description.
> 2. Classifier: Decision model, Semantic, or LLM classifier. See Choosing a classifier.
> 3. Configuration: the classifier's settings, starting from the built-in defaults.
>
> The router is created when you finish the last step, so leaving the wizard part-way saves nothing. A new router starts off, global, after the other global routers. Set its models and routing on its page, then turn it on.
>
> The Routers list shows each router's name and description, classifier, scope, priority, requests over the selected period, and an Active switch. The ⋯ menu on each row has Edit and Delete. Deleting a router also deletes its models and routing.
>
> A router's page has four tabs, plus a Suggestions tab on a semantic router when phrase suggestions are enabled. Its ⋯ menu has View logs, Edit, and Delete.
>
> Overview tab
>
> Router Overview tab showing requests and cost for the last 7 days, the requests split by tier, a facts strip for classifier, tiers, models and routing, and a Taking requests status
>
> * Requests and Cost for the selected period, with the requests split by tier and the cost compared with the previous period. The date picker has presets, custom ranges, and a timezone. The period is kept in the URL, so it is shared by the routers list and the router's page.
> * Finish setting up: a checklist while the classifier or the tiers' models are not set.
> * Facts: classifier and model, tiers and whether session-aware routing is on, how many models are set across how many tiers, and the routing (priority, scope, and whether a condition is set). Select a fact to open its tab.

## Configuration (cont. 1)

> * Status: This router is off with a Turn on button, which opens the edit sheet with the switch already on so you can check the routing before you save. Once on, it reads Taking requests, or No traffic routed here when nothing matched in the period. View requests opens the logs filtered to this router.
>
> Configuration tab
>
> Router Configuration tab with Decision model selected among Decision model, Semantic and LLM classifier, and the definition, signals and examples editors for the Simple, Medium and Complex tiers
>
> Choose the classifier and set it up. Each classifier keeps its own settings, including your reference phrases, so you can switch back without losing anything. The settings are described under Classifiers.
>
> * Decision model: tier guidance (definition, signals, and examples for each tier), plus the model, message history, timeout, and confidence threshold.
> * Semantic: reference phrases for each tier, the embedding configuration, and an optional fallback classifier.
> * LLM classifier: the chat model, its settings, and the classification prompt.
> * Session-aware routing: see Session-aware routing.
>
> Restore defaults restores the built-in phrases and guidance, Discard changes drops unsaved edits, and Save changes applies them. Saved changes apply from the next request; a semantic router first embeds changed phrases in the background (see Status and warmup).
>
> Models tab
>
> Router Models tab with one target per tier: Anthropic claude-haiku-5-5 for Simple, claude-sonnet-5-5 for Medium and claude-opus-5-5 for Complex, each with weight 1, an optional API key and Add Fallback
>
> Pick the model each tier sends requests to. Each target has:
>
> * Provider and Model. Leave one empty to keep the request's value.
> * API Key (optional). Leave it unset to let Bifrost pick the provider's key as usual.
