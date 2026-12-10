---
title: "Command: 0.12upgrade"
category: general
audience: agent
tags: ["terraform-cli"]
source_url: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/0.12upgrade
last_reviewed: 2026-12-10
verified_against: "Terraform CLI v1.9.x command reference snapshot 2026-12-10"
task: "Use Command: 0.12upgrade."
relates_to:
  - by-subject/terraform-cli/general/terraform-cli-0-12upgrade-2.md
---

# Command: 0.12upgrade

> Source: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/0.12upgrade · Verified against: Terraform CLI v1.9.x command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use Command: 0.12upgrade.

The terraform 0.12upgrade command applies several automatic upgrade rules to
help prepare a module that was written for Terraform v0.11 to be used
with Terraform v0.12.

This command is available only in Terraform v0.12 releases. For more information, see the Terraform v0.12 upgrade guide.

## Usage

Usage: terraform 0.12upgrade [options] [dir]

By default, 0.12upgrade changes configuration files in the current working
directory. However, you can provide an explicit path to another directory if
desired, which may be useful for automating migrations of several modules in
the same repository.

When run with no other options, the command will first explain what it is
going to do and prompt for confirmation:

```
$ terraform 0.12upgrade

This command will rewrite the configuration files in the given directory so
that they use the new syntax features from Terraform v0.12, and will identify
any constructs that may need to be adjusted for correct operation with
Terraform v0.12.

We recommend using this command in a clean version control work tree, so that
you can easily see the proposed changes as a diff against the latest commit.
If you have uncommitted changes already present, we recommend aborting this
command and dealing with them before running this command again.

Would you like to upgrade the module in the current directory?
  Only 'yes' will be accepted to confirm.

  Enter a value: yes
```

The 0.12upgrade subcommand requires access to providers used in the
configuration in order to analyze their resource types, so it's important to
run terraform init first to install these. In some rare cases, a configuration
that worked in v0.11 may have syntax errors in v0.12, in which case
terraform init will run in a special mode where it installs only enough to
run the upgrade command, after which you can run terraform init again to
complete initialization.

Many of the rewrite rules are completely automatic, but in some cases the
tool cannot determine enough information from the configuration alone to make
a decision, and so it will instead add a comment to the configuration for
user review. All such comments contain the string TF-UPGRADE-TODO to make
them easier to find.

## Usage (cont. 1)

After upgrading, the configuration will also be reformatted into the standard
Terraform style and expressions rewritten to use the more-readable v0.12 syntax
features.

We recommend running this command with a clean version control work tree so
that you can use VCS tools to review the proposed changes, including any
TF-UPGRADE-TODO comments, and make any revisions required before committing
the change.

Once upgraded the configuration will no longer be compatible with Terraform
v0.11 and earlier. When upgrading a shared module that is called from multiple
configurations, you may need to
fix existing configurations to a previous version
to allow for a gradual upgrade. If the module is published via
a Terraform registry, assign a new *major* version number
to the upgraded module source to represent the fact that this is a breaking
change for v0.11 callers. If a module is installed directly from a version
control system such as Git,
use specific revisions
to control which version is used by which caller.

The command-line options are all optional. The available options are:

* -yes - Skip the initial introduction messages and interactive confirmation.
  Use this when running the command in batch from a script.
* -force - Override the heuristic that attempts to detect if a configuration
  is already written for v0.12 or later. Some of the transformations made by
  this command are not idempotent, so re-running against the same module may
  change the meanings of some expressions in the module.
