---
title: "Ephemeral nodes: FAQ"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/ephemeral-nodes.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Ephemeral nodes: FAQ."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-ephemeral-nodes.md
---

# Ephemeral nodes

> Source: https://tailscale.com/docs/features/ephemeral-nodes.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Ephemeral nodes: FAQ.

## FAQ

#### Can an ephemeral device remove itself from my tailnet?

Yes. Run the [tailscale logout][docs-cli-logout] command on an ephemeral device to remove it from your tailnet
immediately. For example, you can add tailscale logout as a last step in your ephemeral node deployment script to immediately remove it from your tailnet
when the script completes.

Another way is if you created an ephemeral device by running tailscaled with the --state=mem: flag. If the device is running Tailscale v1.30
or later, when the device exits, the tailscaled daemon itself performs tailscale logout which immediately removes the device from your tailnet.

#### How long before ephemeral devices are auto-removed?

Ephemeral devices are auto-removed anywhere normally from 30 to 60 minutes after the last activity. This timeframe is subject to change as we learn more about what works best for Tailscale users. If you want to remove an ephemeral device immediately, run [tailscale logout][docs-cli-logout] as described above.

#### Can I create an ephemeral node without an auth key?

Yes, running Tailscale v1.22 or later. You can run tailscaled with the --state=mem: flag. tailscaled is the
Tailscale daemon that runs on devices that have installed the Tailscale client. The --state=mem: flag registers the
node as an ephemeral node so that the daemon stores state in memory, instead of writing it to disk.

[bl-gh-actions-and-tailscale]: /blog/2021-05-github-actions-and-tailscale

[co-pricing]: /pricing

[docs-access-control]: /docs/features/access-control

[docs-auth-keys]: /docs/features/access-control/auth-keys

[docs-cli-logout]: /docs/reference/tailscale-cli#logout

[docs-device-visibility-see-devices]: /docs/concepts/device-visibility

[docs-kubernetes]: /docs/kubernetes

[docs-tags-auth-key-tag]: /docs/features/tags#best-practices

[docs-tailnet-policy-tags]: /docs/reference/syntax/policy-file#tags

[docs-tailscale-on-aws-lambda]: /docs/install/cloud/aws/aws-lambda

## FAQ (cont. 1)

[docs-tailscale-on-gcr]: /docs/install/cloud/cloudrun

[docs-tailscale-on-heroku]: /docs/install/cloud/heroku

[docs-troubleshooting-same-ip-address]: /docs/reference/troubleshooting/network-configuration/multiple-devices-same-100-x-ip-address
