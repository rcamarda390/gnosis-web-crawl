---
title: "Release stages"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/tailscale-release-stages.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Release stages."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-release-stages-2.md
---

# Release stages

> Source: https://tailscale.com/docs/reference/tailscale-release-stages.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Release stages.

Last validated Mar 25, 2025

Tailscale's features can go through multiple release stages: Alpha, Beta, and General Availability (GA). Use of these features is subject to our [Terms of Service][co-terms].

## Release stages

### Alpha

The feature is available for testing. Alpha releases may be public or private. The feature may have changing requirements and scope, and needs feedback. Alpha releases are not necessarily feature-complete, may not work on all platforms, may not have full functionality in the UI, CLI, or API, and may not be documented. Alpha releases have no technical support obligations.

### Beta

The feature is publicly available for testing environments. The feature needs refinement and broader testing to know it meets users' needs. Beta releases are documented, including any known gaps in functionality or platform support. Beta releases have no technical support obligations.

### General availability (GA)

The feature is publicly available, and ready for production use. Technical support obligations apply to GA features.

## Comparison matrix

|                    | Alpha                                           | Beta                                                                                                                               | GA                               |
| ------------------ | --------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------ |
| Availability       | May be public or private                            | Public                                                                                                                                 | Public                               |
| Breaking changes   | Yes                                                 | Yes, but with some warning                                                                                                             | No                                   |
| Known issues       | Major                                               | Minor                                                                                                                                  | Bugs                                 |
| Platform support   | May only work on one platform                       | Works on all supported platforms by default. Any limitations are documented with the intent they will be addressed in a future update. | Works on all intended platforms      |
| UI/CLI/API support | May have limited UX                                 | May have limited UX                                                                                                                    | Works in all intended UX             |

## Comparison matrix (cont. 1)

|                    | Alpha                                           | Beta                                                                                                                               | GA                               |
| ------------------ | --------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------ |
| Documentation      | Not publicly, or very limited                       | Yes, but may be incomplete                                                                                                             | Yes                                  |
| Service Warranties | Covered under [existing Terms of Service][co-terms] | Not applicable                                                                                                                         | Not applicable                       |
| On by default      | No                                                  | May be for new tailnets                                                                                                                | May be for new and existing tailnets |
