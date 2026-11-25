---
title: "Tailscale skill for coding agents: Example prompts"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-skill.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale skill for coding agents: Example prompts."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-skill.md
---

# Tailscale skill for coding agents

> Source: https://tailscale.com/docs/features/tailscale-skill.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale skill for coding agents: Example prompts.

## Example prompts

The following prompts show the kind of work the skill supports.

Configure a feature on the device you are working on:

```
/tailscale Configure this Ubuntu server as an exit node and advertise it.
```

Draft a policy change for review:

```
/tailscale Write a grant that lets the group:contractors group reach only
the tag:web devices on port 443, and add a test for it.
```

Add Tailscale to an application you are building:

```
/tailscale Add tsnet to this Go service so it listens on my tailnet instead
of a public port.
```

Deploy a workload onto your tailnet:

```
/tailscale Expose this Deployment to my tailnet with the Kubernetes operator.
```

Work through a connectivity problem:

```
/tailscale My two devices connect through DERP instead of directly. Walk
through netcheck output with me and identify why.
```

## Limitations

The skill has the following limitations:

* The skill is an alpha release and is not supported through Tailscale support channels.
* Tailscale configuration syntax and features change. The skill's reference material reflects the state of its repository at the time you installed it, so verify output against this documentation.
* Implicit calls depend on your agent. An agent might answer from its training data instead of loading the skill.
* The skill supplies reference material, not access. It does not authenticate to your tailnet and does not change your configuration.

## Support and feedback

For problems with the skill itself, such as inaccurate guidance, missing coverage, or installation failures, [open an issue in the skill repository][xt-gh-tailscale-skill-issues].

For questions about Tailscale products and features, contact [Tailscale Support][co-support]. Support does not cover the skill or output an agent produced with it.

[co-support]: /contact/support

[docs-aperture]: /docs/aperture

[docs-api]: /docs/reference/tailscale-api

[docs-containers]: /docs/features/containers

[docs-exit-nodes]: /docs/features/exit-nodes

[docs-k8s-operator]: /docs/kubernetes-operator

[docs-subnet-routers]: /docs/features/subnet-routers

[docs-tailnet-policy-file]: /docs/features/tailnet-policy-file

[docs-tailnet]: /docs/concepts/tailnet

[docs-tailscale-ssh]: /docs/features/tailscale-ssh

[docs-tsnet]: /docs/features/tsnet

[xt-gh-tailscale-skill-issues]: https://github.com/tailscale/tailscale-skill/issues
