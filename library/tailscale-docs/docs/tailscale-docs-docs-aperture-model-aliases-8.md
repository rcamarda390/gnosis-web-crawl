---
title: "Model aliases: Limitations"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/model-aliases.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Model aliases: Limitations."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-model-aliases.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-model-aliases-7.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-model-aliases-9.md
---

# Model aliases

> Source: https://tailscale.com/docs/aperture/model-aliases.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Model aliases: Limitations.

## Limitations

Keep the following limitations in mind when designing alias configurations:

* No automatic failover or load balancing: If the selected destination returns an error or is unreachable, Aperture does not fail over to another destination in the array. The destination array is not an automated fallback list. Switching requires an administrator to update the configuration.
* Configured concrete models only: Destinations must be concrete models configured under enabled providers. An alias cannot point to another alias. Bare model names fail destination validation. The provider ID aperture is reserved.
* Name collisions: An alias name overrides any concrete model with the same name, including models used by the Aperture chat interface. Here, defining the alias claude-opus-5-5 intentionally matches the concrete model name and redirects requests for that model to the alias destination. Avoid unintended name collisions that could intercept traffic intended for other models.
* Supported APIs and explicit model names only: Use a supported request format and a client that accepts an explicit model name. Aliases do not add entries to model lists or pickers. Refer to [supported requests and model discovery][ar-supported-requests-and-model-discovery].

## Troubleshooting

Aperture validates alias structure and destination requirements when you save the configuration in the dashboard or through the API. Both errors and warnings reject the save.

## Configuration errors

For configurations that use deprecated virtual, the validation messages use the virtual. prefix instead of model_aliases..

The following structural validation errors prevent configuration saves:

| Condition                                         | Error or warning message                                                                       | Type    |
| ------------------------------------------------- | ---------------------------------------------------------------------------------------------- | ------- |
| Invalid top-level strategy                        | model_aliases.strategy: invalid value "{value}" (valid: "first", "last")                     | Error   |
| Empty alias name                                  | model_aliases.models: model id must not be empty                                             | Error   |
| Null alias object                                 | model_aliases.models.{alias}: model config must not be null                                  | Error   |
| Invalid per-alias strategy                        | model_aliases.models.{alias}.strategy: invalid value "{value}" (valid: "first", "last")      | Error   |
| Missing or empty destination list                 | model_aliases.models.{alias}.dst: must contain at least one destination                      | Error   |
| Empty destination string                          | model_aliases.models.{alias}.dst[{index}]: destination must not be empty                     | Error   |
| Malformed destination string                      | model_aliases.models.{alias}.dst[{index}]: "{destination}" is not a valid provider/model FQN | Error   |
| Both model_aliases and virtual contain values | model_aliases and virtual must not both be nonempty; use model_aliases instead of virtual    | Warning |

The following destination validation errors prevent configuration saves:
