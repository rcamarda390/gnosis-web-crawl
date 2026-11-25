---
title: "Model aliases"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/model-aliases.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Model aliases."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-model-aliases-2.md
---

# Model aliases

> Source: https://tailscale.com/docs/aperture/model-aliases.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Model aliases.

Last validated Oct 22, 2026

A model alias maps a stable, client-facing model name to a concrete provider and model in your Aperture gateway. You can use model aliases to control the models your clients, harnesses, or agents access from a central point (the Aperture configuration), without changing configurations on client devices.

Common use cases include:

* [Switch providers without changing the client model name][ar-switch-providers-without-changing-the-client-model-name]: Reroute requests to a backup provider during an upstream outage.
* [Keep a model family on the latest approved version][ar-keep-a-model-family-on-the-latest-approved-version]: Update underlying model releases without modifying client settings.
* [Give users a task-focused model name][ar-give-users-a-task-focused-model-name]: Provide recognizable names like writing-assistant that route to approved models.

## How aliases resolve

Aperture resolves model aliases using the model_aliases section of the gateway configuration.

To understand how resolution works, distinguish these concepts:

* Model alias: The stable, exact-match name sent in a request's JSON model field. Its configuration is the corresponding entry in model_aliases.models.
* Destination array: The ordered dst array belonging to one alias, not the alias itself and not a retry chain.
* Destination: One string in that array in provider/model format. provider is the key configured under providers, not its display name. The model segment can contain slashes if the provider uses namespaced IDs.
* Strategy: The rule that selects one array entry. The global setting is model_aliases.strategy. The per-alias setting is model_aliases.models.<alias>.strategy.

When a request arrives, Aperture compares the JSON model value against configured aliases. If a match exists, Aperture resolves the alias according to the active strategy and rewrites the request to the selected destination before checking authorization, quotas, hooks, and routing.

## Configuration schema

The model_aliases section accepts the following fields:

| Field                                   | Type             | Required            | Default                           | Description                                                                                                                  |
| --------------------------------------- | ---------------- | ------------------- | --------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| model_aliases.strategy                | string           | No                  | first                           | Default destination selection strategy: first or last.                                                                   |
| model_aliases.models                  | object           | No                  | Empty map                         | Map keyed by the exact alias name the client sends. Refer to the migration note below for the deprecated virtual fallback. |
| model_aliases.models.<alias>          | object           | Yes, for each alias | N/A                               | Alias configuration. The alias name must not be empty. The object must not be null.                                          |
| model_aliases.models.<alias>.dst      | array of strings | Yes                 | N/A                               | One or more provider/model destinations, in selection order.                                                               |
| model_aliases.models.<alias>.strategy | string           | No                  | Inherits model_aliases.strategy | Selection strategy for this alias. Overrides the default with first or last.                                             |

Acceptable strategies are exactly first and last. An omitted or empty global strategy defaults to first. An omitted or empty per-alias strategy inherits the global value.
