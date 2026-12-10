---
title: "Command: plan: Other Options (cont. 1)"
category: general
audience: agent
tags: ["terraform-cli"]
source_url: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/plan
last_reviewed: 2026-12-10
verified_against: "Terraform CLI v1.9.x command reference snapshot 2026-12-10"
task: "Use Command: plan: Other Options (cont. 1)."
relates_to:
  - by-subject/terraform-cli/general/terraform-cli-plan.md
  - by-subject/terraform-cli/general/terraform-cli-plan-4.md
---

# Command: plan

> Source: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/plan · Verified against: Terraform CLI v1.9.x command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use Command: plan: Other Options (cont. 1).

## Other Options (cont. 1)

* -input=false - Disables Terraform's default behavior of prompting for
  input for root module input variables that have not otherwise been assigned
  a value. This option is particularly useful when running Terraform in
  non-interactive automation systems.
* -json - Enables the machine readable JSON UI output.
  This implies -input=false, so the configuration must have no unassigned
  variable values to continue.
* -lock=false - Don't hold a state lock during the operation. This is
  dangerous if others might concurrently run commands against the same
  workspace.
* -lock-timeout=DURATION - Unless locking is disabled with -lock=false,
  instructs Terraform to retry acquiring a lock for a period of time before
  returning an error. The duration syntax is a number followed by a time
  unit letter, such as "3s" for three seconds.
* -no-color - Disables terminal formatting sequences in the output. Use this
  if you are running Terraform in a context where its output will be
  rendered by a system that cannot interpret terminal formatting.
* -out=FILENAME - Writes the generated plan to the given filename in an
  opaque file format that you can later pass to terraform apply to execute
  the planned changes, and to some other Terraform commands that can work with
  saved plan files.

  Terraform will allow any filename for the plan file, but a typical
  convention is to name it tfplan. Do not name the file with a suffix
  that Terraform recognizes as another file format; if you use a .tf suffix
  then Terraform will try to interpret the file as a configuration source
  file, which will then cause syntax errors for subsequent commands.

## Other Options (cont. 2)

  The generated file is not in any standard format intended for consumption
  by other software, but the file *does* contain your full configuration,
  all of the values associated with planned changes, and all of the plan
  options including the input variables. If your plan includes any sort of
  sensitive data, even if obscured in Terraform's terminal output, it will
  be saved in cleartext in the plan file. You should therefore treat any
  saved plan files as potentially-sensitive artifacts.
* -parallelism=n - Limit the number of concurrent operations as Terraform
  walks the graph. Defaults
  to 10.

For configurations using
the local backend only,
terraform plan accepts the legacy command line option
-state.

## Passing a Different Configuration Directory

Terraform v0.13 and earlier accepted an additional positional argument giving
a directory path, in which case Terraform would use that directory as the root
module instead of the current working directory.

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
