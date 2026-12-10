---
title: "Command: init"
category: general
audience: agent
tags: ["terraform-cli"]
source_url: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/init
last_reviewed: 2026-12-10
verified_against: "Terraform CLI v1.9.x command reference snapshot 2026-12-10"
task: "Use Command: init."
relates_to:
  - by-subject/terraform-cli/general/terraform-cli-init-2.md
---

# Command: init

> Source: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/init · Verified against: Terraform CLI v1.9.x command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use Command: init.

> Hands-on: Try the Terraform: Get Started tutorials. For more in-depth details on the init command, check out the Initialize Terraform Configuration tutorial.

The terraform init command initializes a working directory
containing Terraform configuration files. This is the first command that should
be run after writing a new Terraform configuration or cloning an existing one
from version control. It is safe to run this command multiple times.

## Usage

Usage: terraform init [options]

This command performs several different initialization steps in order to
prepare the current working directory for use with Terraform. More details on
these are in the sections below, but in most cases it is not necessary to worry
about these individual steps.

This command is always safe to run multiple times, to bring the working
directory up to date with changes in the configuration. Though subsequent runs
may give errors, this command will never delete your existing configuration or
state.

## General Options

The following options apply to all of (or several of) the initialization steps:

* -input=true Ask for input if necessary. If false, will error if
  input was required.
* -lock=false Disable locking of state files during state-related operations.
* -lock-timeout=<duration> Override the time Terraform will wait to acquire
  a state lock. The default is 0s (zero seconds), which causes immediate
  failure if the lock is already held by another process.
* -no-color Disable color codes in the command output.
* -upgrade Opt to upgrade modules and plugins as part of their respective
  installation steps. See the sections below for more details.
* -json - Enables the machine readable JSON UI output.

## Copy a Source Module

By default, terraform init assumes that the working directory already
contains a configuration and will attempt to initialize that configuration.

Optionally, init can be run against an empty directory with the
-from-module=MODULE-SOURCE option, in which case the given module will be
copied into the target directory before any other initialization steps are
run.

This special mode of operation supports two use-cases:

* Given a version control source, it can serve as a shorthand for checking out
  a configuration from version control and then initializing the working directory
  for it.
* If the source refers to an *example* configuration, it can be copied into
  a local directory to be used as a basis for a new configuration.

For routine use it is recommended to check out configuration from version
control separately, using the version control system's own commands. This way
it is possible to pass extra flags to the version control system when necessary,
and to perform other preparation steps (such as configuration generation, or
activating credentials) before running terraform init.

## Backend Initialization

During init, the root configuration directory is consulted for
backend configuration and the chosen backend
is initialized using the given configuration settings.

Re-running init with an already-initialized backend will update the working
directory to use the new backend settings. Either -reconfigure or
-migrate-state must be supplied to update the backend configuration.

The -migrate-state option will attempt to copy existing state to the new
backend, and depending on what changed, may result in interactive prompts to
confirm migration of workspace states. The -force-copy option suppresses
these prompts and answers "yes" to the migration questions.
Enabling -force-copy also automatically enables the -migrate-state option.

The -reconfigure option disregards any existing configuration, preventing
migration of any existing state.

To skip backend configuration, use -backend=false. Note that some other init
steps require an initialized backend, so it is recommended to use this flag only
when the working directory was already previously initialized for a particular
backend.

The -backend-config=... option can be used for
partial backend configuration,
in situations where the backend settings are dynamic or sensitive and so cannot
be statically specified in the configuration file.
