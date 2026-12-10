---
title: "Command: plan: Resource Targeting"
category: general
audience: agent
tags: ["terraform-cli"]
source_url: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/plan
last_reviewed: 2026-12-10
verified_against: "Terraform CLI v1.9.x command reference snapshot 2026-12-10"
task: "Use Command: plan: Resource Targeting."
relates_to:
  - by-subject/terraform-cli/general/terraform-cli-plan.md
  - by-subject/terraform-cli/general/terraform-cli-plan-3.md
  - by-subject/terraform-cli/general/terraform-cli-plan-5.md
---

# Command: plan

> Source: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/plan · Verified against: Terraform CLI v1.9.x command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use Command: plan: Resource Targeting.

## Resource Targeting

> Hands-on: Try the Target resources tutorial.

You can use the -target option to focus Terraform's attention on only a
subset of resources.
You can use resource address syntax
to specify the constraint. Terraform interprets the resource address as follows:

* If the given address identifies one specific resource instance, Terraform
  will select that instance alone. For resources with either count or
  for_each set, a resource instance address must include the instance index
  part, like aws_instance.example[0].
* If the given address identifies a resource as a whole, Terraform will select
  all of the instances of that resource. For resources with either count
  or for_each set, this means selecting *all* instance indexes currently
  associated with that resource. For single-instance resources (without
  either count or for_each), the resource address and the resource instance
  address are identical, so this possibility does not apply.
* If the given address identifies an entire module instance, Terraform will
  select all instances of all resources that belong to that module instance
  and all of its child module instances.

Once Terraform has selected one or more resource instances that you've directly
targeted, it will also then extend the selection to include all other objects
that those selections depend on either directly or indirectly.

This targeting capability is provided for exceptional circumstances, such
as recovering from mistakes or working around Terraform limitations. It
is *not recommended* to use -target for routine operations, since this can
lead to undetected configuration drift and confusion about how the true state
of resources relates to configuration.

## Resource Targeting (cont. 1)

Instead of using -target as a means to operate on isolated portions of very
large configurations, prefer instead to break large configurations into
several smaller configurations that can each be independently applied.
Data sources can be used to access
information about resources created in other configurations, allowing
a complex system architecture to be broken down into more manageable parts
that can be updated independently.

## Other Options

The terraform plan command also has some other options that are related to
the input and output of the planning command, rather than customizing what
sort of plan Terraform will create. These commands are not necessarily also
available on terraform apply, unless otherwise stated in the documentation
for that command.

The available options are:

* -compact-warnings - Shows any warning messages in a compact form which
  includes only the summary messages, unless the warnings are accompanied by
  at least one error and thus the warning text might be useful context for
  the errors.
* -detailed-exitcode - Returns a detailed exit code when the command exits.
  When provided, this argument changes the exit codes and their meanings to
  provide more granular information about what the resulting plan contains:

  + 0 = Succeeded with empty diff (no changes)
  + 1 = Error
  + 2 = Succeeded with non-empty diff (changes present)

* -generate-config-out=PATH - (Experimental) If import blocks are present in configuration, instructs Terraform to generate HCL for any imported resources not already present. The configuration is written to a new file at PATH, which must not already exist, or Terraform will error. If the plan fails for another reason, Terraform may still attempt to write configuration.
