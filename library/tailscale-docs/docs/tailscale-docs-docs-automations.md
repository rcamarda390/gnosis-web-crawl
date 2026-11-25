---
title: "Automations"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/automations.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Automations."
relates_to:
---

# Automations

> Source: https://tailscale.com/docs/automations.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Automations.

Last validated Dec 14, 2025

Streamline and [automate your Tailscale workflow][ln-tailscale-iac] using official infrastructure as code (IaC) providers, the Tailscale application programming interface (API), webhooks, and integrations.

## Infrastructure as code

[Infrastructure as code (IaC)][docs-iac] is a method of managing infrastructure using machine-readable definition files rather than physical hardware or interactive configuration tools. Tailscale offers official providers for Terraform and Pulumi that let you interact with the [Tailscale API][docs-api] to manage various Tailscale resources, such as access control policies, devices, nameservers, and other configurations.

[Manage Tailscale resources using Terraform](by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-terraform-provider.md) — Use the Terraform Tailscale provider to interact with the Tailscale API.

[Manage Tailscale resources using Pulumi](by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-pulumi-provider.md) — Use the Pulumi Tailscale provider to interact with the Tailscale API.

## API

Tailscale offers an API to let you automate various aspects of your network.

[Tailscale API](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-api.md) — Explore the Tailscale application programming interface (API).

## Webhooks

Webhooks let you subscribe to certain events on your Tailscale network and process the event notifications through an integration or app.

[Webhooks](by-subject/tailscale-docs/docs/tailscale-docs-docs-features-webhooks.md) — Set up a webhook to receive notification of events on your Tailscale network.

## GitOps

[GitOps][xt-opengitops] for Tailscale is an alternative to managing [access control policies][docs-access-control] and the [tailnet policy file][docs-tailnet-policy-file] using the admin console.

[GitOps for Tailscale with Bitbucket](https://tailscale.com/docs/integrations/bitbucket/gitops) — Use a Bitbucket CI to maintain your tailnet policy file as code.

[GitOps for Tailscale with GitLab CI](https://tailscale.com/docs/integrations/gitlab/gitops) — Use a GitLab CI to maintain your tailnet policy file as code.

[GitOps for Tailscale with GitHub Actions](https://tailscale.com/docs/integrations/github/gitops) — Use a GitHub Action to maintain your tailnet policy file as code.

## Tailscale Shortcuts for macOS and iOS

Tailscale works with the Shortcuts app on macOS and iOS to provide several built-in shortcut actions, allowing you to automate tasks. For example, you can create shortcuts to connect your device to a tailnet, use an exit node, or switch user accounts.

[macOS and iOS shortcuts](by-subject/tailscale-docs/docs/tailscale-docs-docs-features-mac-ios-shortcuts.md) — Understand how Tailscale works with the Shortcuts app, allowing you to automate tasks.

[docs-access-control]: /docs/features/access-control

[docs-api]: /docs/reference/tailscale-api

[docs-iac]: /docs/integration-infrastructure-as-code

[docs-tailnet-policy-file]: /docs/features/tailnet-policy-file

[ln-tailscale-iac]: /learn/provision-manage-and-query-tailscale-resources-programmatically-as-code

[xt-opengitops]: https://opengitops.dev
