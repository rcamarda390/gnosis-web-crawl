---
title: "Model aliases: Switch providers without changing the client model name"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/model-aliases.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Model aliases: Switch providers without changing the client model name."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-model-aliases.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-model-aliases-3.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-model-aliases-5.md
---

# Model aliases

> Source: https://tailscale.com/docs/aperture/model-aliases.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Model aliases: Switch providers without changing the client model name.

## Switch providers without changing the client model name

Use a multi-destination alias to switch providers when an upstream provider experiences an outage. This recipe configures claude-opus-5-5 with Vercel, AWS Bedrock Mantle, and Anthropic serving the exact same underlying Claude Opus model.

All three destinations pin the same model release across three providers:

* vercel/anthropic/claude-opus-5.5
* bedrock_mantle/anthropic.claude-opus-5-5
* anthropic/claude-opus-5-5

Native Amazon Bedrock bedrock_model_invoke and bedrock_converse endpoints use AWS-specific schemas and cannot share an API compatibility flag with Anthropic Messages endpoints. To route Claude Messages requests to Bedrock alongside Anthropic and Vercel, configure a Bedrock Mantle provider endpoint using the standard [Anthropic Messages API on AWS Bedrock][xt-bedrock-opus-model-card].

#### Configure the Bedrock Mantle provider

Before defining the alias, make sure that you have configured your Anthropic, Vercel, and Bedrock Mantle providers. Get an [AWS Bedrock API key][xt-bedrock-api-keys] with model access enabled in your target region. Bedrock Mantle supports standard bearer token authentication and does not require AWS SigV4 request signing.

Add the following bedrock_mantle provider fragment under providers:

```json
{
  "providers": {
    "bedrock_mantle": {
      "baseurl": "https://bedrock-mantle.us-east-1.api.aws/anthropic",
      "apikey": "<your-bedrock-api-key>",
      "authorization": "bearer",
      "models": [
        "anthropic.claude-opus-5-5"
      ],
      "cost_basis": "bedrock-mantle",
      "compatibility": {
        "anthropic_messages": true
      }
    }
  }
}
```

Each provider must be enabled, supply valid credentials, and explicitly list its respective model ID in its models array:

* anthropic: includes claude-opus-5-5 with anthropic_messages: true.
* vercel: includes anthropic/claude-opus-5.5 with anthropic_messages: true.
* bedrock_mantle: includes anthropic.claude-opus-5-5 with anthropic_messages: true.

## Switch providers without changing the client model name (cont. 1)

#### Configure and switch the alias

Defining claude-opus-5-5 redirects all requests that use that bare model name, not only the test user's requests. Before saving, grant every affected user access to all three destinations. Users with access only to the Anthropic destination can lose access when the alias selects Vercel or Bedrock Mantle.

To configure provider switching:

1. \[Missing snippet: aperture\_admin\_nav.mdx]

2. Confirm that anthropic, vercel, and bedrock_mantle providers are configured and enabled, with anthropic_messages: true and their respective model IDs listed in models.

3. Merge the following fragment into your configuration. Replace alice@example.com with your test user login:

   ```json
   {
     "model_aliases": {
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
     },
     "grants": [
       {
         "src": ["alice@example.com"],
         "app": {
           "tailscale.com/cap/aperture": [
             { "role": "user" },
             { "models": "vercel/anthropic/claude-opus-5.5" },
             { "models": "bedrock_mantle/anthropic.claude-opus-5-5" },
             { "models": "anthropic/claude-opus-5-5" }
           ]
         }
       }
     ]
   }
   ```

4. Save the configuration.

5. Send a request using claude-opus-5-5:

   ```shell
   curl --fail-with-body http://<aperture-hostname>/v1/messages \
     -H "Content-Type: application/json" \
     -H "anthropic-version: 2023-06-01" \
    -d '{"model":"claude-opus-5-5","max_tokens":1024,"messages":[{"role":"user","content":"Reply with hello."}]}'
   ```

6. Confirm that the request succeeds and that Logs shows model vercel/anthropic/claude-opus-5.5.
