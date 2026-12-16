---
title: "Codex CLI: Non-OpenAI models"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/codex-cli.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Codex CLI: Non-OpenAI models."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-codex-cli.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-codex-cli-5.md
---

# Codex CLI

> Source: https://docs.getbifrost.ai/cli-agents/codex-cli.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Codex CLI: Non-OpenAI models.

## Non-OpenAI models

Bifrost can translate Codex's Responses API requests to other configured
providers. The target model must support the tool calls Codex needs for file
operations, shell commands, and edits. Provider support for streaming,
reasoning items, parallel tools, images, and compaction can also differ.

> [!NOTE]
>
> The current automated Codex cloud harness exercises the OpenAI provider path.
> Treat other provider/model combinations as compatibility targets to validate
> with your selected model before production rollout.

A quick isolation sequence is:

```bash theme={null}
bifrost models list --search claude-opus
bifrost chat --model anthropic/claude-opus-4-6 --message "Reply with OK"
bifrost run codex --model anthropic/claude-opus-4-6
```

Inside Codex, run /status before sending the first task. If Bifrost's error
payload reports a different original_model_requested, Codex did not switch to
the intended model.

## Troubleshooting

### The request still uses gpt-5

The in-session model change did not take effect. Relaunch with the desired
model on the command line and verify it with /status.

### The request is routed to the wrong provider key

Bifrost routes on the model Codex actually sends. Inspect
original_model_requested in the error response or the Bifrost logs. Fixing a
provider-key error will not change Codex's active model.

### 401 Unauthorized

When using Bifrost CLI, run:

```bash theme={null}
bifrost auth status --output json
bifrost models list
```

When configuring Codex manually, confirm that model_provider = "bifrost",
requires_openai_auth = false, and OPENAI_API_KEY contains a Bifrost virtual
key.

When you sign in with your identity provider, a 401 means Bifrost rejected the
auth-openid token. Its issuer or audience does not match the SSO provider
configured in Bifrost. On Okta, the usual cause is authorize and token URLs
that point at the org authorization server (/oauth2/v1/...) instead of a
custom one.

### 403 Access denied: no application role or group mapping

Bifrost validated the identity provider token but found no role for the user.
The access token has no claim that your role mappings read, and no existing
Bifrost user with a role matched its sub or email. Add email and your
role or group claims to the access token, as described for
your identity provider, then
restart Codex and sign in again so it gets a new token.

### Sign-in fails with an offline_access or policy error

The identity provider refused the scopes Codex requested. On Okta, give the
Codex app the Refresh Token grant, and make sure the authorization server
has an access policy rule for that client that allows the Authorization Code
and Refresh Token grants.

## Next steps

* [Bifrost CLI](by-subject/bifrost/quickstart/bifrost-quickstart-cli-getting-started.md)
* [Provider configuration](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration.md)
* [Virtual keys](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md)
