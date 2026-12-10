---
title: "Command: push"
category: general
audience: agent
tags: ["terraform-cli"]
source_url: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/push
last_reviewed: 2026-12-10
verified_against: "Terraform CLI v1.9.x command reference snapshot 2026-12-10"
task: "Use Command: push."
relates_to:
---

# Command: push

> Source: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/push · Verified against: Terraform CLI v1.9.x command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use Command: push.

Important: The terraform push command is no longer functional. We recommend the HCP Terraform CLI integration instead, which allows you to run remote operations in HCP Terraform directly from the command line.

The terraform push command was an early implementation of remote Terraform runs. It allowed teams to push a configuration to a remote run environment in a discontinued version of Terraform Enterprise.

The legacy Terraform Enterprise version that supported terraform push is no longer available, and there are no remaining instances of that version in operation. Without a service to push to, the command is now completely non-functional.
