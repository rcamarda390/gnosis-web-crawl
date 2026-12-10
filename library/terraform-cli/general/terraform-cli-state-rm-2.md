---
title: "Command: state rm: Example: Remove a Particular Instance of a Resource using for_each"
category: general
audience: agent
tags: ["terraform-cli"]
source_url: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/state/rm
last_reviewed: 2026-12-10
verified_against: "Terraform CLI v1.9.x command reference snapshot 2026-12-10"
task: "Use Command: state rm: Example: Remove a Particular Instance of a Resource using for_each."
relates_to:
  - by-subject/terraform-cli/general/terraform-cli-state-rm.md
---

# Command: state rm

> Source: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/state/rm · Verified against: Terraform CLI v1.9.x command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use Command: state rm: Example: Remove a Particular Instance of a Resource using for_each.

## Example: Remove a Particular Instance of a Resource using for_each

A resource defined with the for_each meta-argument
has multiple instances that are each identified by an string. You can
select a particular instance by including an explicit key in your given
address.

However, the syntax for strings includes quotes and the quote symbol often
has special meaning in command shells, so you'll need to use the appropriate
quoting and/or escaping syntax for the shell you are using. For example:

Unix-style shells, such as on Linux or macOS:

```
$ terraform state rm 'packet_device.worker["example"]'
```

Windows Command Prompt (cmd.exe):

```
$ terraform state rm packet_device.worker[\"example\"]
```

PowerShell:

```
$ terraform state rm 'packet_device.worker[\"example\"]'
```
