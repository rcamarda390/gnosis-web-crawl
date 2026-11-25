---
title: "tsidp"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tsidp.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use tsidp."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tsidp-2.md
---

# tsidp

> Source: https://tailscale.com/docs/features/tsidp.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use tsidp.

Last validated Mar 10, 2026

tsidp is a lightweight OIDC/OAuth server that leverages Tailscale's cryptographically guaranteed [network identity][docs-tailscale-identity] to eliminate authentication prompts while also improving security posture. With Tailscale and tsidp, you can securely isolate and authorize any service that supports OIDC/OAuth including self-hosted apps like Grafana and even Model Context Protocol (MCP) servers for private AI deployments with minimal effort.

tsidp is available as an open source project at [https://github.com/tailscale/tsidp][xt-github-tailscale-tsidp].

> Warning:
>
> tsidp is an experimental project. It is under active development and might experience breaking changes.

## How it works

When you run tsidp on your Tailscale network (known as a tailnet), it exposes standard OIDC endpoints so OIDC-capable applications like Grafana and Proxmox can use it as an identity provider. The application performs OIDC discovery against the tsidp endpoints. When a user needs to access the application, the application presents a Log in using Tailscale option, and then redirects the login request to tsidp. tsidp uses the LocalAPI whois functionality to determine the caller's identity. tsidp and the application exchange information with tsidp ultimately sending an ID token and access token to the application. The application can verify the ID token digital signature. Optionally, the application can retrieve userinfo contents to retrieve information such as the user name, email, or picture, if available.

tsidp uses [tsnet][docs-tsnet], which lets applications programmatically make direct connections to devices in your tailnet. Among other functionality, tsnet provides tsidp with access to [LocalAPI][xt-gh-tailscale-tailscale-ipn-localapi], which lets applications programmatically retrieve information about the Tailscale client, including the whois identity.

## Prerequisites

To set up tsidp, you need the following prerequisites:

* A tailnet. If you do not have a tailnet, [sign up](https://login.tailscale.com/start).

* A Tailscale account with [Owner, Admin, or Network admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) permissions, so you can perform the following tasks in the tailnet where you want to set up tsidp:

  * Enable MagicDNS.
  * Enable HTTPS.
  * Edit the tailnet policy file.
  * (Optional) Create an [authentication key][docs-auth-keys] (auth key) or an [OAuth client][docs-oauth-clients]. The purpose is to pre-approve the tsidp instance when it joins your tailnet, without requiring an interactive login.

* A device in your tailnet upon which you will run the tsidp binary.

* (Recommended) Docker installed on your device. This topic assumes you have Docker installed.

* Ability to create a configuration file and run CLI commands so you can run the tsidp binary.

To use tsidp with an application, the application needs to support OIDC/OAuth and needs to know which endpoints to use for a tsidp server. Configuring an application to know which endpoints to use is application-specific, so it is not documented here.

## Configure your tailnet

You need to perform the following tasks to configure your tailnet for tsidp.

## Enable MagicDNS

MagicDNS automatically registers DNS names for devices in your tailnet. Tailnets created on or after October 20, 2022 have MagicDNS enabled by default. For information about enabling MagicDNS, refer to [Enabling MagicDNS][docs-magicdns-enable].

## Enable HTTPS

Enabling HTTPS lets you provision Transport Layer Security (TLS) certificates for devices in your tailnet. The tsidp functionality requires your tsidp server to have a TLS certificate. For information about enabling HTTPS, refer to [Configure HTTPS][docs-enabling-https-configure].
