---
title: "Aperture CLI: Pi"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/cli.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture CLI: Pi."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-cli.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-cli-5.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-cli-7.md
---

# Aperture CLI

> Source: https://tailscale.com/docs/aperture/cli.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture CLI: Pi.

## Pi

The Aperture CLI configures and launches Pi, an extensible terminal coding agent.

* Binary: pi
* Provider types: OpenAI Responses, Anthropic Messages, OpenAI Chat Completions, Google Vertex (Gemini)
* Install: npm install -g --ignore-scripts @earendil-works/pi-coding-agent

Install Pi, run aperture, and select Pi from the main menu. Select the provider, back end, and model when prompted. The Aperture CLI generates a temporary provider extension and loads it with -e. Your existing Pi settings and session history stay unchanged.

The Google Vertex back end uses Gemini, not Google-hosted Anthropic. Select a Gemini model even if a mixed provider lists Claude models. The launcher does not offer a Bedrock back end. Pi has no tool-confirmation flag for the Aperture CLI's YOLO mode to set.

## Oh My Pi

The Aperture CLI configures and launches Oh My Pi, a fork of the Pi coding agent.

* Binary: omp
* Provider types: OpenAI Responses, Anthropic Messages, OpenAI Chat Completions, Google Vertex (Gemini)
* Install: bun install -g @oh-my-pi/pi-coding-agent
* Full-auto flag: --auto-approve

Install Oh My Pi, run aperture, and select Oh My Pi from the main menu. Select the provider, back end, and model when prompted. The Aperture CLI loads a temporary provider extension with -e. Your existing settings and session history stay unchanged.

As with Pi, the Google Vertex back end requires a Gemini model, not Google-hosted Anthropic. The launcher does not offer a Bedrock back end.

## Hermes Agent

The Aperture CLI configures and launches Hermes Agent.

* Binary: hermes
* Provider type: OpenAI Chat Completions
* Install: curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash
* Full-auto flag: --yolo

Install Hermes Agent, run aperture, and select Hermes Agent from the main menu. Select a compatible provider and model when prompted. The launcher sets the following parameters without replacing your existing Hermes configuration:

| Parameter                | Value                                         |
| ------------------------ | --------------------------------------------- |
| --provider             | custom                                      |
| CUSTOM_BASE_URL        | Aperture host with /v1 appended             |
| HERMES_INFERENCE_MODEL | Selected model ID without the provider prefix |

This launcher uses Chat Completions, not OpenAI Responses or Anthropic Messages. To use those APIs with Hermes, follow the [gateway-generated configuration][docs-gateway-setup] instructions instead.

## Bridges

Bridges let you access Aperture without running the Tailscale daemon (tailscaled) on your machine.

## When to use bridges

Use a bridge when:

* Your machine does not have Tailscale installed system-wide.
* You need to connect to Aperture from an environment where you cannot or prefer not to run the Tailscale daemon, such as a CI runner or a container. For an alternative that does not require the Aperture CLI, refer to [connect using ts-unplug][docs-connect-outside-tailnet-ts-unplug].
* You need a separate Tailscale identity for Aperture access.

If you already have Tailscale running and connected, you do not need bridges. Direct endpoints work without any additional setup.

## How bridges work

A bridge gives the Aperture CLI a separate Tailscale identity for reaching an Aperture endpoint. The coding agent connects through the bridge without requiring a system Tailscale connection. The first connection requires Tailscale authentication. The bridge saves its Tailscale state for later connections.

## Create a bridge

1. From the main menu, press s to open settings.
2. Select Bridges.
3. Press a to add a new bridge.
4. Enter a name for the bridge (for example, work or ci-runner).

The Aperture CLI generates a unique ID for the bridge and saves it to your settings.
