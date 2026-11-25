---
title: "Model aliases: Switch providers without changing the client model name (cont. 2)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/model-aliases.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Model aliases: Switch providers without changing the client model name (cont. 2)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-model-aliases.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-model-aliases-4.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-model-aliases-6.md
---

# Model aliases

> Source: https://tailscale.com/docs/aperture/model-aliases.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Model aliases: Switch providers without changing the client model name (cont. 2).

## Switch providers without changing the client model name (cont. 2)

7. During an outage of the primary provider, replace only the model_aliases.models.claude-opus-5-5 object in Administration > Configuration with the following object to select last:

   ```json
   {
     "strategy": "last",
     "dst": [
       "vercel/anthropic/claude-opus-5.5",
       "bedrock_mantle/anthropic.claude-opus-5-5",
       "anthropic/claude-opus-5-5"
     ]
   }
   ```

8. Save the configuration.

9. Repeat the exact same curl request without changing the client payload:

   ```shell
   curl --fail-with-body http://<aperture-hostname>/v1/messages \
     -H "Content-Type: application/json" \
     -H "anthropic-version: 2023-06-01" \
    -d '{"model":"claude-opus-5-5","max_tokens":1024,"messages":[{"role":"user","content":"Reply with hello."}]}'
   ```

10. Confirm that the request succeeds and that Logs now shows model anthropic/claude-opus-5-5.

11. When the primary provider recovers, change strategy back to first and save.

Because Aperture supports only first and last strategies, neither strategy selects middle entries such as bedrock_mantle/anthropic.claude-opus-5-5. To route traffic to Bedrock Mantle during an outage of both primary and secondary providers, move bedrock_mantle/anthropic.claude-opus-5-5 to the first or last position in the dst array.

Provider switching is manual. If the selected destination fails, Aperture does not try another entry. Before relying on the switch, review permissions, quota and hook coverage, credentials, API support, and pricing for all three destinations.

## Keep a model family on the latest approved version

Use a model alias to provide a stable name such as gpt-latest that always routes to your organization's approved flagship model. When you approve a new version, update the alias destination in the gateway configuration. Client applications continue requesting gpt-latest without local changes.

In Aperture, "latest" represents an administrator-maintained configuration choice. Aperture does not automatically detect upstream releases, query provider version APIs, or guarantee upstream availability.

To configure and update a versioned alias:

1. \[Missing snippet: aperture\_admin\_nav.mdx]

2. Confirm that your openai provider is enabled, has openai_chat: true, and explicitly includes both gpt-5.5 and gpt-6-sol in its models array.

3. Merge the following fragment into your configuration. Replace alice@example.com with your test user login:

   ```json
   {
     "model_aliases": {
       "models": {
         "gpt-latest": {
           "dst": ["openai/gpt-5.5"]
         }
       }
     },
     "grants": [
       {
         "src": ["alice@example.com"],
         "app": {
           "tailscale.com/cap/aperture": [
             { "role": "user" },
             { "models": "openai/gpt-5.5" },
             { "models": "openai/gpt-6-sol" }
          ]
         }
       }
     ]
   }
   ```

4. Save the configuration.

5. Send a request using the alias from your test device:

   ```shell
   curl --fail-with-body http://<aperture-hostname>/v1/chat/completions \
     -H "Content-Type: application/json" \
     -d '{"model":"gpt-latest","messages":[{"role":"user","content":"Reply with hello."}]}'
   ```

6. Confirm that the request succeeds and that the dashboard Logs show destination openai/gpt-5.5.

7. Replace only the model_aliases.models.gpt-latest object in Administration > Configuration with the following object:

   ```json
   {
     "dst": ["openai/gpt-6-sol"]
   }
   ```

8. Save the configuration.

## Keep a model family on the latest approved version (cont. 1)

9. Repeat the exact same curl request. Confirm that the request succeeds and that Logs now shows destination openai/gpt-6-sol.

Before approving future upgrades, review capabilities, cost differences, user grants, quotas, and hooks for the new destination.
