---
title: "Command: workspace select"
category: general
audience: agent
tags: ["terraform-cli"]
source_url: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/workspace/select
last_reviewed: 2026-12-10
verified_against: "Terraform CLI v1.9.x command reference snapshot 2026-12-10"
task: "Use Command: workspace select."
relates_to:
---

# Command: workspace select

> Source: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/workspace/select · Verified against: Terraform CLI v1.9.x command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use Command: workspace select.

The terraform workspace select command is used to choose a different
workspace to use for further operations.

## Usage

Usage: terraform workspace select NAME

This command will select another workspace. The named workspace must already
exist.

The supported flags are:

* -or-create - If the workspace that is being selected does not exist, create it. Default is false.

## Example

```
$ terraform workspace list
  default
* development
  jsmith-test

$ terraform workspace select default
Switched to workspace "default".
```
