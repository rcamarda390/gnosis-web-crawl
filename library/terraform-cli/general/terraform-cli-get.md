---
title: "Command: get"
category: general
audience: agent
tags: ["terraform-cli"]
source_url: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/get
last_reviewed: 2026-12-10
verified_against: "Terraform CLI v1.9.x command reference snapshot 2026-12-10"
task: "Use Command: get."
relates_to:
---

# Command: get

> Source: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/get · Verified against: Terraform CLI v1.9.x command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use Command: get.

The terraform get command is used to download and update
modules mentioned in the root module.

## Usage

Usage: terraform get [options]

The modules are downloaded into a .terraform subdirectory of the current
working directory. Don't commit this directory to your version control
repository.

The get command supports the following option:

* -update - If specified, modules that are already downloaded will be
  checked for updates and the updates will be downloaded if present.
* -no-color - Disable text coloring in the output.
