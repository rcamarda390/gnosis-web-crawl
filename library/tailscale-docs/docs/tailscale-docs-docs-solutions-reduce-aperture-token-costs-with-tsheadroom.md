---
title: "Reduce AI token spend without changing your applications"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/reduce-aperture-token-costs-with-tsheadroom.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Reduce AI token spend without changing your applications."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-reduce-aperture-token-costs-with-tsheadroom-2.md
---

# Reduce AI token spend without changing your applications

> Source: https://tailscale.com/docs/solutions/reduce-aperture-token-costs-with-tsheadroom.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Reduce AI token spend without changing your applications.

Last validated Sep 28, 2026

Coding agents and retrieval-augmented generation (RAG) pipelines send large payloads to large language model (LLM) providers on every turn. Tool outputs, build logs, and file listings fill the request body, and the provider bills you for every token in it, even though those tokens rarely change the response.

This guide adds tsheadroom to your [Aperture][docs-aperture] gateway. tsheadroom is a small service that runs in your tailnet and compresses bulky requests as they pass through Aperture. It builds on [Headroom][xt-headroom], the open-source headroom-ai library, which shrinks oversized request bodies while preserving the prompt content. Once configured, Aperture compresses qualifying requests transparently, with no change to your applications. The tool-heavy request used in this guide compresses from roughly 47 to 25 kilobytes, about half the billed tokens on that turn, and adds single-digit milliseconds of latency on a warm worker. The first request after the model loads runs higher.

## How it works

Aperture can hand each request to an external service before it forwards the request to the provider. Aperture calls this mechanism a [guardrail][docs-guardrails], and it runs as a hook on the pre_request event. tsheadroom follows the [custom webhook][docs-build-custom-webhook] pattern to rewrite the request body and make it smaller, so you inspect and shrink traffic centrally without changing the clients that send it.

tsheadroom runs on a Linux host that you provide. In this guide, *host* means the Linux machine you run tsheadroom on, and *device* means tsheadroom's identity in the tailnet, which appears as tsheadroom on the [Machines](https://console.tailscale.com/admin/machines) page of the admin console. It joins the tailnet on its own with a stable MagicDNS name. Clients reach Aperture over the tailnet, and only the LLM provider is external. Refer to [Security notes][ar-security-notes] for how access is gated.

A client app inside the tailnet sends a request to Aperture. Aperture calls tsheadroom (also inside the tailnet) on the pre\_request hook, sending the request body (1). tsheadroom returns modify with a smaller body, or allow (2). Aperture forwards the compressed request, shrinking from about 47 to 25 kilobytes, to the external LLM provider (3).

Aperture calls tsheadroom as a synchronous pre\_request hook over the tailnet, then forwards the compressed request to the provider.

When a request arrives, Aperture calls tsheadroom and sends it the request body. The call is synchronous, so Aperture waits for tsheadroom to answer before it forwards the request. tsheadroom returns modify with a smaller request body when it compressed something. It returns allow when nothing is worth compressing, or when anything goes wrong. The hook uses fail_open, so an unreachable or slow device passes the original request through uncompressed. tsheadroom can add a little latency but never blocks a request.

## Prerequisites

This guide is for platform and infrastructure engineers comfortable editing Aperture's configuration, administering a tailnet, and running a Linux service with Docker.

Before you begin, make sure you have the following:

* A Tailscale network with at least one running Aperture gateway with at least one LLM provider configured, as described in [Set up LLM providers][docs-set-up-providers].

* Permission to edit your Aperture configuration, either on the Administration > Configuration page of the [Aperture admin dashboard][docs-aperture-dashboard-admin] or through the [Aperture configuration API][docs-aperture-configuration].

* A Linux device in the tailnet to run tsheadroom on. This device should have Docker and the Docker Compose plugin installed, and it should have enough memory to hold the model in RAM. The ml variant of Headroom needs roughly 600 MB per worker.

* [Owner, Admin, IT admin, or Network admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) permissions to generate a [Tailscale auth key][docs-auth-keys].

\[Missing snippet: aperture\_tls\_warning.mdx]
