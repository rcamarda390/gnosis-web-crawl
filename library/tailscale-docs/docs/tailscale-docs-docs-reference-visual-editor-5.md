---
title: "Visual policy editor reference: Auto approvers"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/visual-editor.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Visual policy editor reference: Auto approvers."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-visual-editor.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-visual-editor-4.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-visual-editor-6.md
---

# Visual policy editor reference

> Source: https://tailscale.com/docs/reference/visual-editor.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Visual policy editor reference: Auto approvers.

## Auto approvers

Auto approvers tab with Routes section showing 100.100.106.0/24 auto-approved for tag:mytag, and Exit nodes section showing tag:example as an auto-approved exit node.

[Auto approvers][docs-policy-syntax-autoapprovers] are policies that let you automatically approve specific operations, such as advertising subnet routes or exit nodes, without manual intervention.

### Routes

Automatically approve [subnet route][docs-subnets] advertisements from users, groups, and tags. This removes manual approval for subnet routers. Route auto approval lets you scale without administrative bottlenecks.

### Add a route auto approver

Add route auto approver form with fields for route CIDR and approvers selection.

\[Missing snippet: auto\_approvers\_routes\_add.mdx]

### Edit a route auto approver

\[Missing snippet: auto\_approvers\_routes\_edit.mdx]

### Delete a route auto approver

\[Missing snippet: auto\_approvers\_routes\_delete.mdx]

### Exit nodes

Automatically approve users, groups, and tags as [exit nodes][docs-exit-nodes]. This lets designated devices route internet traffic without manual approval. Exit node auto approval supports use cases like regional exit nodes or dedicated privacy infrastructure.

### Add an exit node auto approver

Add exit node auto approver form with field for selecting users, groups, or tags as exit node approvers.

\[Missing snippet: auto\_approvers\_exit\_nodes\_add.mdx]

### Edit an exit node auto approver

\[Missing snippet: auto\_approvers\_exit\_nodes\_edit.mdx]

### Delete an exit node auto approver

\[Missing snippet: auto\_approvers\_exit\_nodes\_delete.mdx]

## Tests

Tests tab with General tests section showing one test for alice@example.com with node:os macos accessing tag:example:80 with tcp or udp protocol, and SSH tests section showing crocus.cat@example.com can access 100.121.20.49 as root user.

For an overview of tests and how they work in the visual policy editor, refer to the [tests section][docs-visual-editor-tests] in the visual policy editor documentation. This reference documents the UI controls and procedures for managing tests.

The Tests tab contains sections for general access tests and SSH-specific tests. Tests act as regression protection, ensuring that policy modifications don't accidentally break existing access patterns.

## General tests

Create validation tests that access control changes must pass before saving. These tests ensure policy modifications don't accidentally revoke important permissions or expose critical systems. Well-designed tests catch configuration errors before they affect production access.

## Add a general test

Add general test form with fields for source, posture attribute, accepted destinations, denied destinations, and protocol selection.

\[Missing snippet: general\_tests\_add.mdx]

## Edit a general test

Edit general test form showing fields for modifying test conditions and assertions.

\[Missing snippet: general\_tests\_edit.mdx]

## Delete a general test

\[Missing snippet: general\_tests\_delete.mdx]

## SSH tests

[SSH tests][docs-policy-syntax-sshtests] let you write validation tests that Tailscale SSH policy changes must pass before you can save them. These tests verify SSH access rules work as intended. SSH tests validate both access permissions and authentication requirements. Tests run automatically when you save policy changes. Failed tests prevent the policy from saving and display error messages indicating which assertions failed.

#### Add an SSH test

Add SSH test form with fields for source, destination, accepted users, checked users, and denied destinations.

\[Missing snippet: ssh\_tests\_add.mdx]

## Edit an SSH test

\[Missing snippet: ssh\_tests\_edit.mdx]
