---
title: "Aperture configuration reference: hooks (cont. 2)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: hooks (cont. 2)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-15.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-17.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: hooks (cont. 2).

## hooks (cont. 2)

| Field            | Type    | Required | Default       | Description                                                                                                                                                                                                                                     |
| ---------------- | ------- | -------- | ------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| disabled       | boolean | No       | false       | Skips this hook when Aperture would otherwise call it. Useful for temporarily disabling a hook without removing its configuration.                                                                                                              |
| fail_policy    | string  | No       | "fail_open" | Behavior when the hook is unreachable or returns an error. fail_open lets the request or response proceed. fail_closed blocks it. Applies to pre_request and pre_response hooks. Aperture rejects a configuration with any other value. |
| preference     | int     | No       | 0           | Execution priority among stacked hooks. Higher values run first. Hooks with equal preference run in alphabetical order by key. Not related to the provider-level preference field.                                                            |
| max_buffer     | string  | No       | "4KB"       | Largest window of streamed response text that a pre_response hook decides on at once, such as "4KB" or "1MB". Refer to [streamed responses][ar-streamed-responses].                                                                       |

## hooks (cont. 3)

| Field            | Type    | Required | Default       | Description                                                                                                                                                                                                                                     |
| ---------------- | ------- | -------- | ------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| block_response | string  | No       | "error"     | How this hook's blocks reach the client: error or message. Aperture rejects a configuration with any other value. Refer to [block and failure responses][ar-block-failure-responses].                                                       |
| fail_response  | string  | No       | "error"     | How this hook's failures under fail_closed reach the client: error or message. Aperture rejects a configuration with any other value. Refer to [block and failure responses][ar-block-failure-responses].                                 |

The timeout field accepts Go duration strings such as 5s, 30s, or 1m. Set to 0 to disable the timeout.

The send_hooks entries in the grants section trigger hooks. A hook specified here does nothing until a grant references it.
