---
title: "What is Aperture?"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/what-is-aperture.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use What is Aperture?."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-what-is-aperture-2.md
---

# What is Aperture?

> Source: https://tailscale.com/docs/aperture/what-is-aperture.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use What is Aperture?.

Last validated Nov 10, 2026

Aperture by Tailscale is an AI agent that works with the machines in your [tailnet][docs-tailnet]. In [Aperture Chat][docs-aperture-chat], you start a task, connect your machines to it, and the agent runs commands on them using your access.

Your files stay on the machines. The agent operates on them in place. It does not copy them to a hosted workspace.

The agent reaches an LLM through Aperture's gateway, a reverse proxy that sits between LLM clients and providers. The gateway holds the provider API keys and adds them to each request, so you do not supply your own key, and it records who made the request. Coding assistants, automated agents, and CI jobs can send their LLM traffic through the same gateway.

\[Missing snippet: aperture\_openai\_compatible\_provider.mdx]

Organizations adopting AI across development, automation, and internal tools face new challenges around security, visibility, and control. API keys are often scattered across developer devices, continuous integration/continuous delivery (CI/CD) systems, and automated agents, increasing the risk of leaks and making credentials difficult to rotate or audit. Teams lack clear insight into who is using which models, how frequently, and at what cost. This makes it difficult for security, platform, and compliance teams to support AI use across every developer, agent, and pipeline without slowing delivery down.

After reading this topic, you'll understand how the Aperture agent works with your machines, how Tailscale identity lets it act as you without distributing API keys, and what visibility Aperture gives you into LLM usage.

## How the agent uses your identity

Tailscale authenticates a device when it joins the [tailnet][docs-tailnet], and Aperture reads that identity through [Tailscale's identity layer][docs-tailscale-identity]. Users do not log in to Aperture separately or hold API keys.

When you connect a machine to a task, the agent runs commands on it with your access. Its privileges on that machine matches yours. A machine is part of a task only after you connect it. The agent will not access a machine you have not connected to. Aperture records the commands the agent runs and attributes them to you for review.

## How the gateway handles LLM requests

Requests from the agent and from other LLM clients pass through the gateway before reaching a provider such as OpenAI, Anthropic, or Google, and responses pass back through it. At this point Aperture adds the provider key, routes the request by model name, records usage and cost, and applies [guardrails][docs-aperture-guardrails].

Clients connect to the Aperture gateway and request a model. Aperture selects a provider that supports both the model and the request's API format. The user must have permission to access the model. Refer to [Supported providers and clients][docs-aperture-provider-compatibility] for setup requirements.
