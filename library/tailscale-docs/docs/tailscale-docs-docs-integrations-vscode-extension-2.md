---
title: "Use the Tailscale extension for Visual Studio Code: Start Tailscale Funnel"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/integrations/vscode-extension.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Use the Tailscale extension for Visual Studio Code: Start Tailscale Funnel."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-vscode-extension.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-vscode-extension-3.md
---

# Use the Tailscale extension for Visual Studio Code

> Source: https://tailscale.com/docs/integrations/vscode-extension.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use the Tailscale extension for Visual Studio Code: Start Tailscale Funnel.

## Start Tailscale Funnel

You can set up [Tailscale Funnel][docs-funnel] inside of VS Code using the command palette or the Tailscale panel. You must have Funnel [enabled in your tailnet access control policies][docs-funnel-setup] to take advantage of this feature.

The VS Code extension lets you expose one port on your local machine to the public internet with Funnel. To expose multiple ports, use the [Funnel CLI][docs-funnel-examples].

> Note:
>
> To use Funnel, you must [enable MagicDNS][docs-magicdns-enabling-magicdns] and [HTTPS certificates][docs-enabling-https] in the admin console, and [add the appropriate node attribute][docs-funnel-node-attribute-required] (nodeAttrs) to your tailnet policy file.

### Using the Funnel panel

Your browser does not support the video tag.

1. Open the panel. You can use the keyboard shortcut CMD + J.
2. Enter the local port you want to expose over the internet in the port field.
3. Select Start to begin serving this port over the internet.

You can open the public URL in your default browser or copy it to your clipboard. To edit the existing Funnel configuration in this panel, change the port number and select the Update button.

### Using Funnel from the command palette

Your browser does not support the video tag.

1. Open the command palette with the keyboard shortcut COMMAND+SHIFT+P.
2. Type Tailscale to explore all the extension's commands.
3. To start Tailscale Funnel, choose Tailscale: Share port publicly using Funnel.
4. Enter the port number that you wish to share through Funnel.

### Port discovery

Your browser does not support the video tag.

When you start a local server from VS Code, Tailscale will ask if you'd like to share that port over the internet with Funnel.

## Troubleshooting the machine explorer in the VS Code extension

If the Machine explorer isn't working as expected, we recommend the following steps:

1. Check that Tailscale SSH is enabled in access control policies on the machines you want to connect to. For now, this functionality is only available on Linux devices and macOS devices running our [open source Tailscale + tailscaled CLI][docs-macos-variants]. This means that some features of the Machine explorer won't work for Windows devices, iOS/Android devices, or macOS devices running the App Store or Standalone variant of the macOS app.
2. Check that your [access control policies][docs-access-control] are set to [allow Tailscale SSH access][docs-tailscale-ssh] between your local machine and the machine you want to connect to.
3. Make sure that you're using a valid username that already exists on the machine. If you need to change the username to something else, right-click on the machine and select Change SSH username from the context menu.

## Troubleshooting Funnel in the VS Code extension

If Funnel isn't working as expected, we recommend the following steps:

1. Check to make sure that Tailscale is signed in and active. On macOS and Windows, you can do this by selecting the Tailscale icon in your OS status bar. On Linux, run tailscale status in your CLI.
   If you have signed in to multiple Tailscale accounts on your device, make sure that the correct account is active.
2. Make sure that your tailnet [access controls][docs-access-control] are [configured to allow Tailscale Funnel][docs-funnel-setup] on your device.
3. Make sure that [MagicDNS and HTTPS Certificates are enabled][docs-enabling-https] in your tailnet.
4. Make sure tailscale is available in the environment path. You can check this by running tailscale status in your CLI; if no command is found, you may need to add the Tailscale executable to your path. Alternatively, you can set its path using the tailscale.path setting in VS Code.
