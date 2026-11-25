---
title: "MCP server proxying"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/mcp-server.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use MCP server proxying."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-mcp-server-2.md
---

# MCP server proxying

> Source: https://tailscale.com/docs/aperture/mcp-server.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MCP server proxying.

Last validated Sep 29, 2026

Aperture can aggregate tools and resources from multiple remote [Model Context Protocol][xt-mcp-spec] (MCP) servers and expose them to AI agents through a single /v1/mcp endpoint. This lets you centralize MCP tool management behind your Aperture proxy with the same identity-based access control used for LLM providers. This page covers MCP protocol connectors specifically. For HTTP API connectors, refer to the [connectors feature guide][docs-aperture-connectors].

Aperture acts as an MCP server when communicating with AI agent clients and as an MCP client when communicating with remote MCP servers. Clients connect to Aperture's /v1/mcp endpoint and access an aggregated list of all tools and resources from every configured remote server.

## Use cases

MCP server proxying addresses the following use cases:

* Centralized tool access: Aggregate tools from multiple MCP servers behind a single endpoint. AI agents connect to one URL instead of managing connections to each server individually.
* Identity-based access control: Control which users can access which MCP tools and resources using the same Tailscale identity and grants system used for LLM providers.
* Dynamic tool discovery: Register and unregister MCP servers at runtime. When a server comes online, its tools become available automatically. When it goes offline, Aperture removes its tools.
* Protocol compatibility: Connect MCP servers that use different protocol versions. Aperture auto-detects whether each server supports Streamable HTTP or legacy SSE and handles the translation.

## Key MCP concepts

The [Model Context Protocol][xt-mcp-spec] defines a standard way for AI agents to discover and use external capabilities. The following concepts are relevant to configuring MCP in Aperture:

* Tools: Functions that LLMs can discover and call, such as searching a database or running a command.
* Resources: Contextual data identified by URI that LLMs can read, such as file contents or API responses.
* Streamable HTTP: The current MCP transport protocol that uses a single HTTP endpoint for bidirectional communication.
* Legacy SSE: The deprecated MCP transport that uses Server-Sent Events. Aperture supports both transports for backward compatibility.

## Prerequisites

Before you can use MCP server proxying, you need the following:

* Aperture enabled for your [tailnet][docs-tailnet]. Refer to [get started with Aperture][docs-aperture-get-started] if you have not set this up.
* At least one MCP server accessible from the Aperture host over your tailnet.
* The URL of each MCP server's endpoint (for example, http://mcp-server.example.ts.net:8080/v1/mcp).

> Note:
>
> The connectors configuration section is always available. The connectors feature flag is deprecated, so do not add it to a new configuration. The legacy mcp.servers syntax also remains available.

## Get started

To configure MCP server proxying in Aperture, add remote servers, grant users access to MCP tools, and connect an MCP client.
