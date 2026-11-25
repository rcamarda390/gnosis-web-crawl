---
title: "Tailscale and the OSI model"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts/tailscale-osi.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale and the OSI model."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailscale-osi-2.md
---

# Tailscale and the OSI model

> Source: https://tailscale.com/docs/concepts/tailscale-osi.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale and the OSI model.

Last validated Jan 5, 2026

The [OSI (Open Systems Interconnection) model][xt-osi] is a theoretical framework designed to help describe how network communications function. It divides the process into seven hierarchical layers, each with specific characteristics and interactions with the layers directly above and below it. The following table summarizes each of these layers.

## Tailscale and the OSI model (continued 1)

| #  | Layer                                   | Description                                                                                                                                                                                                                                                            |
| :- | :------------------------------------------ | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 7  | [Application layer][ar-application-layer]   | The application layer provides network services and protocols that enable applications to exchange data with other applications. It's the closest layer to end-users.                                                                                                      |
| 6  | [Presentation layer][ar-presentation-layer] | The presentation layer is a category that represents anything related to data encoding, formatting, compression, decompression, and translating data between the application layer and the network.                                                                        |
| 5  | [Session layer][ar-session-layer]           | The session layer is a category that involves anything related to sessions or connections between applications. This includes establishing, maintaining, and terminating sessions, as well as session recovery and error handling.                                         |
| 4  | [Transport layer][ar-transport-layer]       | The transport layer ensures complete data transfer with error checking and data flow control. It involves protocols like TCP and UDP.                                                                                                                                      |
