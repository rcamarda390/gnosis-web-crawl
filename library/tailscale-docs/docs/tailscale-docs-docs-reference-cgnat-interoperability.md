---
title: "CGNAT interoperability"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/cgnat-interoperability.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use CGNAT interoperability."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-cgnat-interoperability-2.md
---

# CGNAT interoperability

> Source: https://tailscale.com/docs/reference/cgnat-interoperability.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CGNAT interoperability.

Last validated Jul 1, 2026

Tailscale assigns addresses in the [CGNAT range][docs-ip-addresses] (100.64.0.0/10). To protect this range, the Linux client installs a firewall rule that drops any traffic in it that is not valid Tailscale traffic.

> Note:
>
> CGNAT interoperability applies only to Linux clients. Windows and macOS do not implement the drop rule.

That default assumes Tailscale is the only thing using the range. But 100.64.0.0/10 is the general carrier-grade NAT range, and some organizations already run their own infrastructure there, including:

* Existing VPNs or private networking systems.
* Kubernetes clusters (for example, API servers in CGNAT address space).
* Subnet-routed internal services.

The drop rule cannot tell legitimate internal traffic apart from spoofed Tailscale traffic, so it blocks both. As a result, devices cannot reach local CGNAT-addressed services while Tailscale is running. Disabling the drop rule lets those devices use Tailscale and reach internal CGNAT-addressed services at the same time.

Only disable the drop rule if you have non-Tailscale services in 100.64.0.0/10. If you do not, keep it enabled.

## Least privilege model behavior change

> Danger:
>
> If you disable the CGNAT drop rule and RPF is not enabled, your system is more vulnerable to spoofed traffic.

Disabling the CGNAT drop rule removes a built-in protection against IP spoofing from local networks.

Without the drop rule, a device on the local network could send packets that appear to come from a Tailscale IP. This weakens Tailscale's default [least-privilege model][ln-least-privilege].

To mitigate this, make sure Reverse Path Filtering (RPF) is enabled:

* RPF verifies packets arrive on the correct interface.
* Prevent spoofed traffic from being accepted.
* Enabled by default on modern Linux distributions.

### Verify RPF status

On many distributions, you can check the RPF status with:

```shell
sysctl net.ipv4.conf.all.rp_filter
```

* 0: disabled (not recommended)
* 1: strict
* 2: loose

> Note:
>
> Some distributions such as Fedora, disable RPF globally and enable it on a per-interface basis. You can replace all with your particular interface name. For example, using sysctl net.ipv4.conf.wlp2s0.rp_filter will check the wlp2s0 interface.

### Troubleshoot RPF warnings

You may receive warnings indicating:

* CGNAT drop rule is disabled.

  This means:

  * The system may accept spoofed CGNAT traffic.

* RPF is not enabled.

  This means:

  * You should enable RPF or apply firewall controls.

## Disable the CGNAT drop rule

Modify your [tailnet policy file][docs-tailnet-policy-file] to disable the CGNAT drop rule with the [disable-linux-cgnat-drop-rule node attribute][docs-policy-file-attr].

This example targets all devices tagged internal-subnet-routers.

```json
{
  "nodeAttrs": [
    {
      "target": ["tag:internal-subnet-routers"],
      "attr": ["disable-linux-cgnat-drop-rule"]
    }
  ]
}
```

Removing the attribute restores the drop rule automatically.

## Verify the CGNAT drop rule is disabled

Use the iptables command with the -L flag (list):

```shell
iptables -L
```

Check the ts-input chain has a RETURN rule instead of a DROP rule for 100.64.0.0/10.
