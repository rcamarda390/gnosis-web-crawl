---
title: "Command: plan"
category: general
audience: agent
tags: ["terraform-cli"]
source_url: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/plan
last_reviewed: 2026-12-10
verified_against: "Terraform CLI v1.9.x command reference snapshot 2026-12-10"
task: "Use Command: plan."
relates_to:
  - by-subject/terraform-cli/general/terraform-cli-plan-2.md
---

# Command: plan

> Source: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/plan · Verified against: Terraform CLI v1.9.x command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use Command: plan.

The terraform plan command creates an execution plan, which lets you preview
the changes that Terraform plans to make to your infrastructure. By default,
when Terraform creates a plan it:

* Reads the current state of any already-existing remote objects to make sure
  that the Terraform state is up-to-date.
* Compares the current configuration to the prior state and noting any
  differences.
* Proposes a set of change actions that should, if applied, make the remote
  objects match the configuration.

> Hands-on: Try the Terraform: Get Started tutorials. For more in-depth details on the plan command, check out the Create a Terraform Plan tutorial.

The plan command alone does not actually carry out the proposed changes You can use this command to check whether the proposed changes match what
you expected before you apply the changes or share your changes with your
team for broader review.

If Terraform detects that no changes are needed to resource instances or to
root module output values, terraform plan will report that no actions need
to be taken.

If you are using Terraform directly in an interactive terminal and you expect
to apply the changes Terraform proposes, you can alternatively run
terraform apply directly. By default, the "apply" command
automatically generates a new plan and prompts for you to approve it.

You can use the optional -out=FILE option to save the generated plan to a
file on disk, which you can later execute by passing the file to
terraform apply as an extra argument. This two-step workflow
is primarily intended for when
running Terraform in automation.

If you run terraform plan without the -out=FILE option then it will create
a *speculative plan*, which is a description of the effect of the plan but
without any intent to actually apply it.

## Command: plan (continued 1)

In teams that use a version control and code review workflow for making changes
to real infrastructure, developers can use speculative plans to verify the
effect of their changes before submitting them for code review. However, it's
important to consider that other changes made to the target system in the
meantime might cause the final effect of a configuration change to be different
than what an earlier speculative plan indicated, so you should always re-check
the final non-speculative plan before applying to make sure that it still
matches your intent.

## Usage

Usage: terraform plan [options]

The plan subcommand looks in the current working directory for the root module
configuration.

Because the plan command is one of the main commands of Terraform, it has
a variety of different options, described in the following sections. However,
most of the time you should not need to set any of these options, because
a Terraform configuration should typically be designed to work with no special
additional options for routine work.

The remaining sections on this page describe the various options:

* Planning Modes: There are some special alternative
  planning modes that you can use for some special situations where your goal
  is not just to change the remote system to match your configuration.
* Planning Options: Alongside the special planning
  modes, there are also some options you can set in order to customize the
  planning process for unusual needs.
  + Resource Targeting is one particular
    special planning option that has some important caveats associated
    with it.
* Other Options: These change the behavior of the planning
  command itself, rather than customizing the content of the generated plan.
