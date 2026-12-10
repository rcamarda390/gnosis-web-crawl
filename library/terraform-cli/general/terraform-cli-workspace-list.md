---
title: "Command: workspace list"
category: general
audience: agent
tags: ["terraform-cli"]
source_url: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/workspace/list
last_reviewed: 2026-12-10
verified_against: "Terraform CLI v1.9.x command reference snapshot 2026-12-10"
task: "Use Command: workspace list."
relates_to:
---

# Command: workspace list

> Source: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/workspace/list · Verified against: Terraform CLI v1.9.x command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use Command: workspace list.

The terraform workspace list command is used to list all existing workspaces.

## Usage

Usage: terraform workspace list

The command will list all existing workspaces. The current workspace is
indicated using an asterisk (*) marker.

## Example

```
$ terraform workspace list
  default
* development
  jsmith-test
```
