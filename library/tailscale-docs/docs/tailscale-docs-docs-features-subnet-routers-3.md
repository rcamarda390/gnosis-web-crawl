---
title: "Subnet routers: Connect to Tailscale as a subnet router"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/subnet-routers.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Subnet routers: Connect to Tailscale as a subnet router."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-subnet-routers.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-subnet-routers-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-subnet-routers-4.md
---

# Subnet routers

> Source: https://tailscale.com/docs/features/subnet-routers.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Subnet routers: Connect to Tailscale as a subnet router.

## Connect to Tailscale as a subnet router

After installing Tailscale, you need to configure the device to function as a subnet router by enabling IP forwarding and advertising the subnet routes you want to make available. These steps transform a standard Tailscale node into a gateway for other networks.

#### Linux

To use a Linux device as a subnet router, you need to complete two essential configurations: enabling IP forwarding and advertising subnet routes. Linux devices make particularly good subnet routers due to their stability and networking capabilities.

1. Enable IP forwarding.
2. Advertise subnet routes.

#### Enable IP forwarding

> Tip:
>
> When enabling IP forwarding, ensure your firewall denies traffic forwarding by default. This is the default setting for standard firewalls like ufw and firewalld. Blocking traffic forwarding by default prevents unintended routing of traffic.

IP forwarding is required to use a Linux device as a subnet router. This kernel setting lets the system forward network packets between interfaces, essentially functioning as a router. The process for enabling IP forwarding varies between Linux distributions. However, the following instructions work in most cases.

If your Linux system has a /etc/sysctl.d directory, use:

```shell
echo 'net.ipv4.ip_forward = 1' | sudo tee -a /etc/sysctl.d/99-tailscale.conf
echo 'net.ipv6.conf.all.forwarding = 1' | sudo tee -a /etc/sysctl.d/99-tailscale.conf
sudo sysctl -p /etc/sysctl.d/99-tailscale.conf
```

Otherwise, use:

```shell
echo 'net.ipv4.ip_forward = 1' | sudo tee -a /etc/sysctl.conf
echo 'net.ipv6.conf.all.forwarding = 1' | sudo tee -a /etc/sysctl.conf
sudo sysctl -p /etc/sysctl.conf
```

> Warning:
>
> If your Linux node uses firewalld, you might need to allow masquerading due to a [known issue][xt-gh-tailscale-issue-3416]. As a workaround, you can allow masquerading with this command:
>
> ```shell
> firewall-cmd --permanent --add-masquerade
> ```

#### Advertise subnet routes

## Connect to Tailscale as a subnet router (cont. 1)

After you enable IP forwarding, run tailscale set with the --advertise-routes flag. It accepts a comma-separated list of subnet routes.

```shell
sudo tailscale set --advertise-routes=192.0.2.0/24,198.51.100.0/24
```

Make sure to replace the subnets in the example above with the correct ones for your network. All platforms except Apple TV support both IPv4 and IPv6 subnets. Apple TV only supports IPv4 subnets.

If the device is authenticated by a user who can advertise the specified route in [autoApprovers][docs-policy-syntax-autoapprovers], the subnet router's routes will automatically be approved. You can also advertise any subset of the routes allowed by autoApprovers in the tailnet policy file. If you'd like to expose default routes (0.0.0.0/0 and ::/0), consider using [exit nodes][docs-exit-nodes] instead.

[docs-policy-syntax-autoapprovers]: /docs/reference/syntax/policy-file#autoapprovers

[docs-exit-nodes]: /docs/features/exit-nodes

#### macOS

When using macOS as a subnet router, the setup process is simplified because IP forwarding is automatically enabled when you advertise routes. Simply configure which subnet routes to advertise, and macOS handles the underlying networking requirements.

> Note:
>
> If you are using the Mac App Store variant or Standalone variant, enabling command line interface (CLI) integration is a prerequisite for this section. Refer to the [CLI topic][docs-cli-macos] for instructions on installing the tailscale command in your $PATH environment variable.
>
> If you don't want to install the command, you can always execute commands (like up and status) by appending them to your Tailscale app location, like so:
>
> ```shell
> /Applications/Tailscale.app/Contents/MacOS/Tailscale set --advertise-routes=192.0.2.0/24,198.51.100.0/24
> ```

After you enable IP forwarding, run tailscale set with the --advertise-routes flag. It accepts a comma-separated list of subnet routes.
