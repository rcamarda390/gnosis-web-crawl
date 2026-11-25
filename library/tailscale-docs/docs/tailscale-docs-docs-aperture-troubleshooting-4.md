---
title: "Troubleshooting Aperture: Requests blocked or changed by a guardrail"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Troubleshooting Aperture: Requests blocked or changed by a guardrail."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-troubleshooting.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-troubleshooting-3.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-troubleshooting-5.md
---

# Troubleshooting Aperture

> Source: https://tailscale.com/docs/aperture/troubleshooting.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting Aperture: Requests blocked or changed by a guardrail.

## Requests blocked or changed by a guardrail

Your organization can run [guardrails][docs-aperture-guardrails] that check requests before they reach the model and responses before they reach your client. A guardrail can block a request or response, or change it. The following symptoms come from a guardrail, not from the model or the client:

* An error with request blocked by guardrail or response blocked by guardrail: A guardrail blocked the request or response. The status is 403 unless the admin sets another. Many agents retry errors, so the same error can repeat several times.
* An error with guardrail hook unavailable (HTTP 503): Aperture couldn't reach a guardrail that must check every request, so it blocked the request.
* An answer that says the request was blocked: The guardrail returned its block message as the answer. The message comes from your organization's policy, not from the model.
* The agent runs a different command than the model proposed, or skips one: A guardrail changed or removed the tool call before the agent ran it. The model might mention the mismatch or try the original call again.
* The answer pauses before the agent runs a tool: Aperture holds tool calls until the response finishes and the guardrail decides.

A response that a guardrail blocks still counts toward your usage and quotas, because the provider already generated it.

If you're an Aperture user, contact your Aperture admin. Include the time of the request and the message you received.

If you're an Aperture admin, check the guardrail's own logs for its decision. To keep a record of what guardrails changed or blocked, send [revisions][docs-aperture-hook-revisions] to an asynchronous hook. If agents retry a block in a loop, set the hook's block_response to "message". For details, refer to [block and failure responses][docs-aperture-block-responses].

## Web portal access issues

Check portal access separately from model access:

* Cannot open the web portal: The web portal is available by default, so a grant that sets enable_portal to false (or legacy configurations using enable_chat_ui: false) is the usual cause. Confirm no grant disables it for the user.
* Chat picker is empty: The user can open the web portal but has no chat-compatible model. Confirm the user's models grant covers at least one model whose provider declares a chat-compatible compatibility flag (anthropic_messages, openai_chat, openai_responses, gemini_generate_content, or google_generate_content).
* A granted, chat-compatible model is missing: The model's provider is likely configured in [passthrough mode][docs-use-passthrough-mode] with no fallback apikey. A passthrough-only provider serves only requests that carry a client credential, so Aperture hides its models from the portal's chat interface even though they still appear in the /v1/models endpoint. To make the model available in chat, configure a fallback apikey for the provider.
* Expected models are missing: If you curate the picker with chat_models, only models matching a non-hidden entry appear. Confirm the model matches an entry.

For setup steps, refer to [set up the chat UI][docs-set-up-chat-ui].

## Aperture device becomes unreachable

If your Aperture gateway becomes unreachable, check whether its device is expired or missing on the [Machines](https://console.tailscale.com/admin/machines) page of the Tailscale admin console.

Aperture displays a warning banner in the admin dashboard when a node key is within 7 days of expiring. This banner is visible only to admin users.

If the device has expired or was deleted, contact [Tailscale support][co-contact-support] to restore gateway access. To prevent key expiry, disable it for the Aperture device from the [Machines](https://console.tailscale.com/admin/machines) page. Refer to the [key expiry documentation][docs-key-expiry] for more information.
