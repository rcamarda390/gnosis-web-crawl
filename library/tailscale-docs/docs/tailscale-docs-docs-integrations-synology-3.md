---
title: "Access Synology NAS from anywhere: Limitations and known issues"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/integrations/synology.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Access Synology NAS from anywhere: Limitations and known issues."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-synology.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-synology-2.md
---

# Access Synology NAS from anywhere

> Source: https://tailscale.com/docs/integrations/synology.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Access Synology NAS from anywhere: Limitations and known issues.

## Limitations and known issues

* If you upgrade Synology from DSM6 to DSM7, you will need to uninstall and then reinstall the Tailscale app. Do not run the Synology DSM7 upgrade over Tailscale or you might lose your connection during the upgrade.

* If you uninstall then re-install the Tailscale app and the NAS can no longer connect to your tailnet, refer to the [Troubleshooting][ar-troubleshooting] section for instructions.

* Tailscale uses [hybrid networking mode][docs-userspace-networking] on Synology, which means that if you share subnets, they will be reachable over UDP and TCP, but not necessarily pingable.

* Other Synology packages cannot make outgoing connections to your other Tailscale nodes by default on DSM7. Refer to [Enable outbound connections][ar-enable-outbound-connections] for instructions.

* Tailscale on Synology currently can do --advertise-routes but not --accept-routes. This means that if you have other [subnet routers][docs-subnets], devices on those other subnets will not yet be able to reach your NAS or devices on its local subnet.

* [Tailscale SSH][docs-tailscale-ssh] does not run on Synology. You can use the provided SSH server in DSM instead.

Some of these limitations are imposed on Tailscale by the DSM7 sandbox. Refer to our [Synology tracking issue on GitHub][xt-gh-tailscale-issue-1995] for the latest status on the above issues.

## Special thanks

Special thanks to [Guilherme de Maio (nirev)][xt-gh-nirev], who contributed the original [Synology-Tailscale package builder][xt-gh-tailscale-synology]. Tailscale now maintains this package builder and produces our official Synology packages.

[ar-enable-outbound-connections]: #enable-outbound-connections

[ar-schedule-auto-updates]: #schedule-automatic-updates

[ar-troubleshooting]: #troubleshooting

[bl-how-nat-traversal-works]: /blog/how-nat-traversal-works

[co-download]: /download

[docs-access-control]: /docs/features/access-control

[docs-cli]: /docs/reference/tailscale-cli

[docs-exit-nodes]: /docs/features/exit-nodes

[docs-sharing]: /docs/features/sharing

[docs-sso-providers]: /docs/integrations/identity

[docs-subnets]: /docs/features/subnet-routers

[docs-tailscale-ssh]: /docs/features/tailscale-ssh

[docs-tailscaled]: /docs/reference/tailscaled

[docs-userspace-networking]: /docs/concepts/userspace-networking

[pk-home]: https://pkgs.tailscale.com

[pk-stable-synology]: https://pkgs.tailscale.com/stable/#spks

[pk-unstable-synology]: https://pkgs.tailscale.com/unstable/#spks

[xt-gh-nirev]: https://github.com/nirev

[xt-gh-synology-packages]: https://github.com/SynoCommunity/spksrc/wiki/Synology-and-SynoCommunity-Package-Architectures

[xt-gh-tailscale-cli-synology]: https://github.com/tailscale/tailscale/blob/main/cmd/tailscale/cli/configure-synology.go

[xt-gh-tailscale-issue-1995]: https://github.com/tailscale/tailscale/issues/1995

[xt-gh-tailscale-synology]: https://github.com/tailscale/tailscale-synology

[xt-synology-docs-install]: https://kb.synology.com/en-sg/DSM/tutorial/How_to_install_applications_with_Package_Center

[xt-synology-docs-ssh]: https://kb.synology.com/en-id/DSM/tutorial/How_to_login_to_DSM_with_root_permission_via_SSH_Telnet

[xt-wikipedia-tuntap]: https://en.wikipedia.org/wiki/TUN/TAP
