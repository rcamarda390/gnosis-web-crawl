---
title: "Building and installing the AWS CLI from source"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-source-install.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Building and installing the AWS CLI from source."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-source-install-2.md
---

# Building and installing the AWS CLI from source

> Source: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-source-install.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Building and installing the AWS CLI from source.

This topic describes how to install or update from source to the latest release of the AWS Command Line Interface (AWS CLI) on supported operating systems.

For information on the latest releases of AWS CLI, see the [AWS CLI version 2 Changelog](https://raw.githubusercontent.com/aws/aws-cli/v2/CHANGELOG.rst) on GitHub.

Important
AWS CLI versions 1 and 2 use the same aws command name. If you previously installed AWS CLI version 1, see [Migration guide for the AWS CLI version 2](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration.md).

Topics
+ Why build from source?
+ Quicksteps
+ Step 1: Setup all requirements
+ Step 2: Configuring the AWS CLI source installation
+ Step 3: Building the AWS CLI
+ Step 4: Installing the AWS CLI
+ Step 5: Verifying the AWS CLI installation
+ Workflow examples
+ Troubleshooting AWS CLI install and uninstall errors
+ Next steps

## Why build from source?

<a name="source-getting-started-install-why"></a>

The AWS CLI is [available as pre-built installers](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-install.md) for most platforms and environments as well as a Docker image.

Generally, these installers provide coverage for most use-cases. The instructions for installing from source are to help with the use-cases our installers do not cover. Some of these use-cases include the following:
+ The pre-built installers do not support your environment. For example, ARM 32-bit is not supported by the pre-built installers.
+ The pre-built installers have dependencies your environment lacks. For example, Alpine Linux uses [musl](https://musl.libc.org/), but the current installers require glibc causing the pre-built installers to not immediately work.
+ The pre-built installers require resources your environment restricts access to. For example, security hardened systems might not give permissions to shared memory. This is needed for the frozen aws installer.
+ The pre-built installers are often blockers for maintainers in package managers, as full control over the building process for code and packages is preferred. Building from source enables distribution maintainers a more streamlined process to keep the AWS CLI updated. Enabling maintainers provides customers more up-to-date versions of the AWS CLI when installing from a 3rd party package manager such asbrew, yum, and apt.
+ Customers that patch AWS CLI functionality require building and installing the AWS CLI from source. This is especially important for community members that want to test changes they've made to the source prior to contributing the change to the AWS CLI GitHub repository.
