---
title: "Model aliases: Configuration schema (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/model-aliases.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Model aliases: Configuration schema (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-model-aliases.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-model-aliases-3.md
---

# Model aliases

> Source: https://tailscale.com/docs/aperture/model-aliases.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Model aliases: Configuration schema (cont. 1).

## Configuration schema (cont. 1)

An omitted or empty model_aliases.models map defines no aliases in that map. An alias routes requests only when a client sends its exact name.

Use model_aliases rather than deprecated virtual. Aperture reads virtual only when model_aliases has neither a nonempty strategy nor any entries in models. Move old entries instead of populating both sections, which blocks saving.

## Selection strategies

The selection strategy determines which destination Aperture picks from the dst array:

* first selects index 0, the first destination in the array.
* last selects the last destination in the array.

A per-alias strategy overrides the global default. If a destination array contains only one entry, Aperture selects that entry whether the strategy is first or last. If an array contains more than two entries, definitions between the first and last entries are never selected by either strategy. Aperture validates all entries in the array, including unselected middle entries.

The following snippet illustrates how global and per-alias strategies interact:

```json
{
  "model_aliases": {
    "strategy": "last",
    "models": {
      "claude-opus-5-5": {
        "strategy": "first",
        "dst": [
          "vercel/anthropic/claude-opus-5.5",
          "bedrock_mantle/anthropic.claude-opus-5-5",
          "anthropic/claude-opus-5-5"
        ]
      }
    }
  }
}
```

In this example, the per-alias strategy: "first" overrides the global setting, so Aperture routes requests for claude-opus-5-5 to vercel/anthropic/claude-opus-5.5. If you remove the per-alias strategy field, the alias inherits global strategy: "last", which selects anthropic/claude-opus-5-5. Because there is no middle selection strategy, selecting bedrock_mantle/anthropic.claude-opus-5-5 requires moving that entry to the first or last position in the array.

This example illustrates the inheritance hierarchy. Because a global change affects every alias that inherits it, it is best practice to use the per-alias strategy field for outage mitigation and operational changes instead of the global strategy.

No selection strategy discovers model versions, retries other destinations, or balances traffic across entries. An Aperture gateway admin must manually update the configuration file to change the model alias assignment or strategy.

## Destination requirements

Every destination in a dst array must satisfy these requirements:

* The provider part must identify an enabled, configured provider in the providers map. It cannot use the reserved provider ID aperture.
* The model part must match a model explicitly listed in that provider's models array. A wildcard in the provider configuration does not satisfy this check.
* A destination must be formatted as provider/model. Bare model names or references to other aliases are not valid. Aperture resolves an alias once to a concrete model, not another alias.
* All distinct destinations in an array must share at least one API compatibility flag, such as anthropic_messages.
* The selected destination must support the exact API format sent by the client. For example, if the client sends Anthropic Messages requests, the selected destination must have anthropic_messages: true. API compatibility across destinations and client request support are separate conditions.

Aperture validates every destination when you save the configuration. If an inactive destination is misconfigured, the save is rejected even if the active destination is valid.
