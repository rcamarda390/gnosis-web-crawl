---
title: "Command: apply: Apply Options (cont. 2)"
category: general
audience: agent
tags: ["terraform-cli"]
source_url: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/apply
last_reviewed: 2026-12-10
verified_against: "Terraform CLI v1.9.x command reference snapshot 2026-12-10"
task: "Use Command: apply: Apply Options (cont. 2)."
relates_to:
  - by-subject/terraform-cli/general/terraform-cli-apply.md
---

# Command: apply

> Source: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/apply · Verified against: Terraform CLI v1.9.x command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use Command: apply: Apply Options (cont. 2).

## Apply Options (cont. 2)

  terraform plan - Customize how Terraform will create the plan. Only available when you run terraform apply without a saved plan file.

For configurations using
the local backend only,
terraform apply also accepts the legacy options
-state, -state-out, and -backup.

## Passing a Different Configuration Directory

Terraform v0.13 and earlier also accepted a directory path in place of the
plan file argument to terraform apply, in which case Terraform would use
that directory as the root module instead of the current working directory.

That usage was deprecated in Terraform v0.14 and removed in Terraform v0.15.
If your workflow relies on overriding the root module directory, use
the -chdir global option
instead, which works across all commands and makes Terraform consistently look
in the given directory for all files it would normally read or write in the
current working directory.

If your previous use of this legacy pattern was also relying on Terraform
writing the .terraform subdirectory into the current working directory even
though the root module directory was overridden, use
the TF_DATA_DIR environment variable
to direct Terraform to write the .terraform directory to a location other
than the current working directory.
