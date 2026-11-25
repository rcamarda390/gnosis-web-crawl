---
title: "Using AWS CLI v1-to-v2 Migration Tool to upgrade AWS CLI version 1 to AWS CLI version 2"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-migration-tool.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Using AWS CLI v1-to-v2 Migration Tool to upgrade AWS CLI version 1 to AWS CLI version 2."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-migration-tool-2.md
---

# Using AWS CLI v1-to-v2 Migration Tool to upgrade AWS CLI version 1 to AWS CLI version 2

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-migration-tool.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using AWS CLI v1-to-v2 Migration Tool to upgrade AWS CLI version 1 to AWS CLI version 2.

This topic describes the AWS CLI v1-to-v2 Migration Tool.

We recommend that users of AWS CLI version 1 upgrade to AWS CLI version 2 to access new features and enhanced performance. There are changes in behavior between AWS CLI version 1 and AWS CLI version 2 that might require you to update your scripts or commands to get the same behavior. The AWS CLI v1-to-v2 Migration Tool analyzes bash scripts containing AWS CLI version 1 commands and detects usage of features that have been updated with breaking changes in AWS CLI version 2. Additionally, the tool can automatically modify your scripts to fix most issues that it detects. This tool improves the upgrade experience by automatically detecting and modifying AWS CLI version 1 commands in bash scripts to prevent unexpected issues when upgrading to version 2.

Compared to Upgrade Debug Mode, the AWS CLI v1-to-v2 Migration Tool is a standalone tool and does not require executing AWS CLI commands. For a thorough comparison between the Upgrade Debug Mode and the AWS CLI v1-to-v2 Migration Tool see [Using AWS CLI Migration Tools to Mitigate Breakage](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration.md) in [Migration guide for the AWS CLI version 2](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration.md).

For more details, see [Breaking changes between AWS CLI version 1 and AWS CLI version 2](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md) in [New features and changes in the AWS CLI version 2](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md).

## How it Works

<a name="migration-tool-how-it-works"></a>

The AWS CLI v1-to-v2 Migration Tool is a Python package capable of linting bash scripts that use AWS CLI version 1. Being a static linter, it does not depend on the version of AWS CLI version 1 that you may have installed on your machine. The linter is invoked through the command line, where the local file path to the bash script is supplied as a parameter.

The migration tool can also automatically produce a modified bash script that resolves most findings that it detects by modifying the AWS CLI version 1 commands used in the script. The migration tool modifies commands so that they are compatible with AWS version 2 and retains the behavior of version 1.

For some findings, the AWS CLI v1-to-v2 Migration Tool can detect them but not offer an automatic fix. In these cases, the migration tool flags them as detections that require manual review.

See Limitations for an exhaustive list of breaking changes and automatic fixes that the AWS CLI v1-to-v2 Migration Tool supports.

## Prerequisites

<a name="migration-tool-prerequisites"></a>

### Python
<a name="migration-tool-prerequisites-python"></a>

To use this tool, you must have Python 3.9 or later installed.

To verify that you have a correct Python version installed, run the following command in a terminal and confirm the output shows a Python version of at least 3.9.

```bash
$ python3 --version
```

If you have an older version of Python, or do not have Python installed, you can download a compatible version from the [official Python download page](https://www.python.org/downloads/).

### pip
<a name="migration-tool-prerequisites-pip"></a>

In addition to having a compatible version of Python installed, you must have pip installed.

To verify that pip is installed, run the following command:

```bash
$ python3 -m pip --version
```

If you have pip installed, you will see an output similar to the following:

```
pip 25.0.1 from ~/.local/lib/python3.13/site-packages (python 3.13)
```

If you do not have pip installed, see [Install pip](https://docs.aws.amazon.com/cli/v1/userguide/install-linux.html#install-linux-pip-pip).

## Installation

<a name="migration-tool-installation"></a>

Install the AWS CLI v1-to-v2 Migration Tool in a new virtual environment:

```bash
$ python3 -m venv .venv
$ source .venv/bin/activate
$ python3 -m pip install aws-cli-migrate
```

## Usage

<a name="migration-tool-usage"></a>
