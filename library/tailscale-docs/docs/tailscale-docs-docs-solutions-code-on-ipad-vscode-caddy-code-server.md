---
title: "Code on iPad using Visual Studio Code, Caddy, and code-server"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/code-on-ipad-vscode-caddy-code-server.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Code on iPad using Visual Studio Code, Caddy, and code-server."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-code-on-ipad-vscode-caddy-code-server-2.md
---

# Code on iPad using Visual Studio Code, Caddy, and code-server

> Source: https://tailscale.com/docs/solutions/code-on-ipad-vscode-caddy-code-server.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Code on iPad using Visual Studio Code, Caddy, and code-server.

Last validated Oct 16, 2025

[Visual Studio Code][xt-vs-code] (VS Code) has quickly become the text editor many people use for their day-to-day work. Its cross-platform compatibility, speed, and vast library of extensions make it a popular choice.

Coder.com's [code-server][xt-gh-code-server] lets you run VS Code on a server and access it on any device, including an iPad. However, [code-server isn't safe to expose over the public internet][xt-gh-code-server-expose], which usually leads to installing a public-facing SSH proxy or an HTTP reverse proxy like nginx in front of it. Tailscale eliminates all that, giving you a fast, private connection no matter where you are.

In this guide you'll set up code-server and use Tailscale to connect to it securely from an iPad. When you're done, you'll have a secure development environment you can access anywhere.

## Prerequisites

To complete this guide, you'll need the following:

* A Tailscale account. [Create a free Personal account](https://login.tailscale.com/start) if you don't have one already.
* A server to host code-server. This guide assumes you're using an Ubuntu 24.04 server and you have sudo access to install and run services. You can also install code-server on other platforms
* The Tailscale client installed and running on your server so you can connect to it securely. Follow the [Install Tailscale on Linux][docs-install-linux] instructions if you're using Ubuntu, or [download and install Tailscale][co-download] manually.
* An iPad with Tailscale installed and running to access your VS Code server through a web browser. [Download and install Tailscale][co-download] on your device. You can also use an Android tablet or a laptop as long as they're running Tailscale.
* [MagicDNS][docs-magicdns] enabled for your tailnet, so you can use your server's MagicDNS hostname and use HTTPS certificates.

## Step 1: Verify your Tailscale setup

Before you set up code-server, confirm you can connect to your server in your tailnet. Start by getting [your machine's Tailscale IP address][docs-ip-and-dns-addresses].

If you're logged into your server already, you can find the Tailscale IP address with the following command:

```shell
tailscale ip --4
```

Copy the 100.x.y.z address. After you've found it, type exit to end your session.

Now start a new session that uses your Tailscale IP address:

```shell
ssh <username>@<copied 100.x.y.z address>
```

After you connect successfully, you can set up code-server.
