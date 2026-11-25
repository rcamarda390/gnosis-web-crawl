---
title: "Model aliases: Give users a task-focused model name"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/model-aliases.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Model aliases: Give users a task-focused model name."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-model-aliases.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-model-aliases-5.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-model-aliases-7.md
---

# Model aliases

> Source: https://tailscale.com/docs/aperture/model-aliases.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Model aliases: Give users a task-focused model name.

## Give users a task-focused model name

Evaluate a model for writing tasks, then give users a recognizable name such as writing-assistant. Users do not need to know its provider-specific model ID. The alias does not appear automatically in model pickers.

An alias provides routing convenience only. It does not modify system prompts, enforce tone, or add specialized capabilities to the underlying model.

To configure a task-focused alias:

1. \[Missing snippet: aperture\_admin\_nav.mdx]

2. Confirm that your openai provider is enabled and lists gpt-5.4-mini under models with openai_chat: true.

3. Merge the following fragment into your configuration:

   ```json
   {
     "model_aliases": {
       "models": {
         "writing-assistant": {
           "dst": ["openai/gpt-5.4-mini"]
         }
       }
     },
     "grants": [
       {
         "src": ["alice@example.com"],
         "app": {
           "tailscale.com/cap/aperture": [
             { "role": "user" },
             { "models": "openai/gpt-5.4-mini" }
           ]
         }
       }
     ]
   }
   ```

4. Save the configuration.

5. Send a request with a writing prompt:

   ```shell
   curl --fail-with-body http://<aperture-hostname>/v1/chat/completions \
     -H "Content-Type: application/json" \
     -d '{"model":"writing-assistant","messages":[{"role":"user","content":"Draft a short meeting follow-up."}]}'
   ```

6. Confirm that the response returns generated text and Logs records destination openai/gpt-5.4-mini.

7. Share the exact alias name writing-assistant and supported API requirements with your team. Instruct users to enter the name directly in clients that support explicit model configuration.

## Access and usage

Grants, quotas, hooks, and usage tracking use the resolved destination. Captured request bodies also contain the rewritten destination model, not the alias.

## Grants

Aperture grants authorize access to the resolved destination model, not the model alias name. To use an alias, a user must have:

* An Aperture role grant, such as { "role": "user" }.
* A model capability granting access to the destination model, such as { "models": "openai/gpt-5.4-mini" }. For setup, refer to [grant access to models][docs-grant-model-access].

If you configure a multi-destination alias for provider switching, grant access to all destinations in the array before starting a switch. Access to a destination model also lets users request that concrete model directly. Model aliases do not prevent direct requests or restrict access to destination models.

To verify access controls, test negative permissions using a separate user account:

1. Identify a separate test user account with a user role.
2. Verify that no grants in the Aperture configuration or tailnet policy file grant that user access to the alias destination model. Keep your administrative grants intact.
3. Send a request specifying the alias as that test user.
4. Confirm that Aperture returns HTTP 404 with a message such as does not have permission to use model that names the destination, not the alias.

## Quotas

Model-scoped quotas evaluate the resolved destination model rather than the alias name. When Aperture evaluates a request, it matches quota capabilities against the destination FQN.

Keep the following behaviors in mind:

* Shared buckets across destinations: If destination grants reference the same quota bucket, such as daily:<user>, usage accrues to that bucket regardless of which destination serves the request. A destination change does not create an alias-specific bucket.
* Destination pricing: Aperture calculates cost using the destination's configured or inferred pricing. Switching to a differently priced destination changes how quickly requests consume quota.
* Quotas across models: Quota capabilities without a models restriction apply to all accessible models, including any model resolved through an alias.

For full quota configuration options and bucket rules, refer to [Quotas][docs-quotas-config].
