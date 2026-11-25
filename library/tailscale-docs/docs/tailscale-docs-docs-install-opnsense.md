---
title: "Using OPNsense with Tailscale"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/install/opnsense.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Using OPNsense with Tailscale."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-install-opnsense-2.md
---

# Using OPNsense with Tailscale

> Source: https://tailscale.com/docs/install/opnsense.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using OPNsense with Tailscale.

Last validated Dec 4, 2025

[OPNsense][xt-opnsense] is an open source router and firewall platform built using FreeBSD. Tailscale can be installed on an OPNsense platform, joining it to your WireGuard-based mesh network.

> Note:
>
> OPNsense is a community supported platform for Tailscale.
>
> As of OPNsense v24.711, an os-tailscale community plugin is available.
>
> It can be installed through the GUI. System > Firmware > Plugins. Check the box Show community plugins.
>
> This plugin does not require any of the following command-line steps.

## Installation

Connect to the console of OPNsense using SSH or another preferred method. Select option 8) Shell and ensure you are the root user.

First we must download the ports tree. More information about this can be found in the OPNsense [documentation][xt-opnsense-included], and the FreeBSD ports [documentation][xt-freebsd-install].

```shell
# opnsense-code ports
Updating OPNsense repository catalogue...
...
Cloning into '/usr/ports'...
...
Your branch is up to date with 'origin/master'.
```

Make sure to run opnsense-code ports again even if you have done so previously, to update the ports tree to current versions. The version of Tailscale in the FreeBSD ports is periodically updated for new releases. More information on updates can be found below.

Once the ports tree is downloaded, execute the following steps as root to install Tailscale.

```shell
# cd /usr/ports/security/tailscale
# make install
```

Once installed, start and enable the tailscaled daemon and verify that Tailscale is working properly with tailscale version.

```shell
# service tailscaled enable
# service tailscaled start
# tailscale version
root@opnsense:~ # tailscale version
1.56.1
  go version: go1.21.5
```

## Connect

To add the OPNsense machine as a node in your tailnet run the following command as root:

```shell
# tailscale up
To authenticate, visit:
    https://tailscale.com/a/abc123abc123
```

You'll be asked to authenticate to Tailscale in your browser. This is an appropriate time to specify other useful options such as [subnet-routes][docs-subnets], [exit nodes][docs-exit-nodes], and so on.

Once started, Tailscale should appear in the list of interfaces in the OPNsense UI. It can be used in firewall rules and other OPNsense functions.

The OPNsense UI with the TLSCL interface enabled.

## Configure firewall rules

After Tailscale connects, its interface appears in the OPNsense interface list, but OPNsense does not assign it automatically. Until you assign the interface and add a firewall rule, the default firewall policy blocks incoming Tailscale traffic to the OPNsense host, including ping, SSH, and web UI access. To confirm this, go to Firewall > Log Files > Live View and look for traffic on the tailscale0 interface that is blocked by the default deny policy.

To permit tailnet traffic to reach the OPNsense host, assign the interface and add a firewall rule.

1. Go to Interfaces > Assignments.
2. In the New interface section, select tailscale0 from the device drop-down menu, then select + to add it.
3. Select the new interface to edit it. Select Enable interface, enter a description such as tailscale, then select Save.
4. Select Apply changes.
5. Go to Firewall > Rules and select the Tailscale interface.
6. Select Add to create a rule. Set Action to Pass, enter a description, then select Save.
7. Select Apply changes.

After you apply the rule, devices in your tailnet can reach the OPNsense host over Tailscale.

> Note:
>
> A pass rule that matches all traffic lets any device in your tailnet reach the OPNsense host. To restrict access, create a Firewall > Aliases entry containing the Tailscale IP addresses of the devices that require access, then use that alias as the rule source.
