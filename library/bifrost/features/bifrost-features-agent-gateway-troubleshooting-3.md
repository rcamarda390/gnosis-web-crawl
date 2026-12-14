---
title: "Troubleshooting: A stream disconnected"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/troubleshooting.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Troubleshooting: A stream disconnected."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-troubleshooting.md
  - by-subject/bifrost/features/bifrost-features-agent-gateway-troubleshooting-2.md
---

# Troubleshooting

> Source: https://docs.getbifrost.ai/features/agent-gateway/troubleshooting.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Troubleshooting: A stream disconnected.

## A stream disconnected

Retrieve the task to see whether it is still working. Reconnect with SubscribeToTask if the agent supports it. Disconnecting a client stream does not cancel the task. Use CancelTask if you intend to stop the work.

An agent can reject cancellation or subscription. Read the protocol error and its advertised capabilities rather than treating every disconnect as a gateway failure.

## gRPC cannot find the agent

Check the dialed authority. It must contain the registration name as the first DNS label, such as library-research.a2a.example.com:443. A generic load-balancer hostname does not identify an agent.

Check wildcard DNS, TLS termination, HTTP/2 forwarding, the public-to-local port mapping, and whether both gRPC server settings were present at startup. With Helm, expose the listener through an additional Service or deployment-specific routing. See [gRPC setup](by-subject/bifrost/features/bifrost-features-agent-gateway-configuration.md).

## Push notifications are unavailable

Set the gateway's External Client URL to an address the agent can reach. Check that the upstream agent supports push notifications and that Bifrost has a configured persistent config store.

If configuration succeeds but delivery fails, distinguish the agent-to-Bifrost Push notification from Bifrost-to-client Push delivery. Inspect delivery attempts for callback authentication, HTTP errors, or timeouts. Private callback targets are blocked by default. See [push notifications](by-subject/bifrost/features/bifrost-features-agent-gateway-push-notifications.md).

## The logs look incomplete

Check the time filter and permissions first. A long session or event list is paginated. Use the next-page control rather than assuming the first page is the entire conversation.

For missing LLM or MCP logs, inspect [correlation headers](by-subject/bifrost/features/bifrost-features-agent-gateway-integrating-your-agent.md). For missing raw bytes, enable capture before making a new HTTP request. gRPC and local push configuration reads do not provide upstream raw HTTP captures.

Content-logging restrictions may hide bodies while retaining metadata. A file URI can also point to content your browser cannot access. Inspect the structured payload to distinguish a missing file from a failed preview.
