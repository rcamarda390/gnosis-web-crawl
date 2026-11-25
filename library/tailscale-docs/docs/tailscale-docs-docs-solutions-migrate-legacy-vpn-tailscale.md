---
title: "Migrate from a legacy VPN to Tailscale"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/migrate-legacy-vpn-tailscale.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Migrate from a legacy VPN to Tailscale."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-migrate-legacy-vpn-tailscale-2.md
---

# Migrate from a legacy VPN to Tailscale

> Source: https://tailscale.com/docs/solutions/migrate-legacy-vpn-tailscale.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migrate from a legacy VPN to Tailscale.

Last validated Jan 5, 2026

## Introduction

Legacy VPNs may not be sufficient to protect modern networks, and they typically need more setup, management, and maintenance compared to Tailscale. Tailscale is a mesh VPN service designed for protection of modern and legacy networks. Tailscale is built on the WireGuard® protocol, providing performance, privacy, and security by default.

To start your migration, you'll create a small network by installing and configuring Tailscale on two devices. Unlike a traditional VPN, you won't need a central gateway server. Next, you'll explore access controls to customize access within your network, and you'll explore how to configure Domain Name System (DNS) settings for handling DNS queries. When you complete the steps in this guide, you'll have a mesh network with end-to-end encrypted connections. You can build upon this network to completely migrate from a legacy VPN to Tailscale.

This guide applies to running Tailscale on your entire network. Benefits of running a Tailscale network include:

* End-to-end encryption using WireGuard.
* Fewer re-authentications required.
* More reliable connectivity.
* No hardware required.
* Automatic encryption key management.
* Better network performance.
* Easier maintenance of access controls.
* More comprehensive logging.
* Automatically registered DNS names for devices in your network (through [MagicDNS][docs-magicdns]).

## How Tailscale differs from legacy VPNs

Legacy VPNs often use a central server maintained by the user to create and manage encryption keys and client setup, and also to tunnel all network traffic between devices.

Tailscale uses WireGuard for creation of encryption keys, and the control plane handles key management. Tailscale provides client downloads and scripts to streamline installation. Tailscale facilitates direct connections between devices where possible. In the cases where it is not possible, a global set of relay servers to facilitate the network traffic, but these relays never decrypt the WireGuard tunnels between your devices.

## Prerequisites

To follow this guide, you need:

* An email account. Tailscale natively supports the following identity providers:

  * Apple
  * Google, including Gmail and Google Workspace (G Suite)
  * GitHub
  * Microsoft, including Microsoft Accounts, Microsoft 365, Active Directory, and Microsoft Entra ID

  If you are using a different identity provider, you need to take additional steps. Refer to [Setting up Okta][docs-sso-okta], [Setting up OneLogin][docs-sso-onelogin], or [Custom OIDC providers][docs-sso-custom-oidc], depending on which identity provider you use.

* Two devices on which to install the Tailscale client. For example, you can use laptops, desktops, servers, and cell phones as the devices. Tailscale runs on most operating systems, including Linux, Windows, macOS, iOS, and Android.
