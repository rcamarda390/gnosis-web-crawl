---
title: "Command: logout"
category: general
audience: agent
tags: ["terraform-cli"]
source_url: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/logout
last_reviewed: 2026-12-10
verified_against: "Terraform CLI v1.9.x command reference snapshot 2026-12-10"
task: "Use Command: logout."
relates_to:
---

# Command: logout

> Source: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/logout · Verified against: Terraform CLI v1.9.x command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use Command: logout.

The terraform logout command is used to remove credentials stored by
terraform login. These credentials are API tokens for HCP Terraform,
Terraform Enterprise, or any other host that offers Terraform services.

## Usage

Usage: terraform logout [hostname]

If you don't provide an explicit hostname, Terraform will assume you want to
log out of HCP Terraform at app.terraform.io.

Note: the API token is only removed from local storage, not destroyed on
the remote server, so it will remain valid until manually revoked.

## Credentials Storage

By default, Terraform will remove the token stored in plain text in a local CLI
configuration file called credentials.tfrc.json. If you have configured a
credentials helper program, Terraform
will use the helper's forget command to remove it.
