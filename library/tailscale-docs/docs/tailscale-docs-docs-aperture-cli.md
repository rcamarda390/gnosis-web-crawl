---
title: "Aperture CLI"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/cli.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture CLI."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-cli-2.md
---

# Aperture CLI

> Source: https://tailscale.com/docs/aperture/cli.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture CLI.

Last validated Sep 29, 2026

> Note: Aperture CLI is currently in alpha.

The Aperture CLI configures and runs coding agents to connect through your [Aperture gateway][docs-aperture]. It handles environment variables, configuration files, and [provider type][ar-provider-type] selection automatically, so you can start a coding session without editing configuration by hand.

## Use cases

The Aperture CLI addresses the following use cases:

* Quick agent setup: Launch a coding agent with the correct Aperture configuration in seconds, without manually editing environment variables or configuration files.
* Multi-agent management: Switch between the [supported agents][ar-supported-agents] and provider types from a single interface.
* Bridge access: Connect to Aperture from devices that do not have the Tailscale daemon installed.
* Team onboarding: Give team members a consistent way to connect their coding tools to the shared Aperture gateway.

## Prerequisites

Before you use the Aperture CLI, confirm you have the following:

* An Aperture gateway with at least one [configured provider][docs-set-up-providers].

- Network access to the Aperture gateway URL. Find your gateway details at [aperture.tailscale.com][xt-aperture-setup].

* At least one [supported coding agent][ar-supported-agents] installed on your device. If you don't have one, the Aperture CLI provides install commands for each agent.
* [Go][xt-go-install] v1.26.6 or later installed on the device where you plan to install aperture-cli.

## Install the Aperture CLI

You can install the Aperture CLI using go install or by building it from the [Aperture repository on GitHub][xt-gh-aperture-cli]. These instructions cover using go install.

1. Install the Aperture CLI using go install:

   ```shell
   go install github.com/tailscale/aperture-cli/cmd/aperture@latest
   ```

2. Verify the installation by running the Aperture CLI:

   ```shell
   aperture
   ```

   The Aperture CLI attempts to connect, then displays the main menu on success or a setup guide if the connection fails. If you receive a command-not-found error, confirm that your Go bin directory is in your $PATH.

## Connect to Aperture

The Aperture CLI connects to your Aperture gateway on startup and verifies your provider configuration.

1. Run the Aperture CLI:

   ```shell
   aperture
   ```

   The Aperture CLI connects to your saved endpoint automatically. If no endpoint is saved, it starts with http://ai. To use another URL, run aperture -endpoint <url>, or add or select an endpoint under Settings > Aperture Endpoints.

2. Wait for the connection check to complete.

   The Aperture CLI queries the Aperture gateway for its list of configured providers and their [API compatibility][docs-provider-compatibility]. If the host is unreachable, the setup guide offers options to edit the endpoint URL or retry.

3. After a successful connection, the Aperture CLI displays the main menu with your available coding agents.

   The Aperture CLI saves the connected host to your settings and uses it automatically on the next launch.
