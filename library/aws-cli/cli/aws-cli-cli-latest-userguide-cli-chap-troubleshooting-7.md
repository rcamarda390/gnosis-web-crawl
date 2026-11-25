---
title: "Troubleshooting errors for the AWS CLI: The \"aws --version\" command returns a version after uninstalling the AWS CLI (co"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Troubleshooting errors for the AWS CLI: The \"aws --version\" command returns a version after uninstalling the AWS CLI (co."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-troubleshooting.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-troubleshooting-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-troubleshooting-8.md
---

# Troubleshooting errors for the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-troubleshooting.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting errors for the AWS CLI: The "aws --version" command returns a version after uninstalling the AWS CLI (co.

## The "aws --version" command returns a version after uninstalling the AWS CLI (cont. 1)

   If you still have a version listed in the output, the AWS CLI was most likely installed using a different method or there are multiple versions. If you don't know which method you installed the AWS CLI, follow the instructions for each uninstall method for the [AWS CLI version 1](https://docs.aws.amazon.com/cli/v1/userguide/cli-chap-install.html) and [AWS CLI version 2](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-uninstall.md) appropriate to your operating system until no version output is received.
Note
If you used a package manager to install the AWS CLI (pip, apt, brew, etc.), you must use the same package manager to uninstall it. Be sure to follow the instructions provided by the package manager on how to uninstall all versions of a package.
Back to top

## The AWS CLI processed a command with an incomplete parameter name

<a name="tshoot-parameter-abbrev"></a>

Possible cause: You used a recognized abbreviation of the AWS CLI parameter
Since the AWS CLI is built using Python, the AWS CLI uses the Python argparse library, including the [allow_abbrev](by-subject/python/3/python-3-library-argparse.md) argument. Abbreviations of parameters are recognized by the AWS CLI and processed.
The following [create-change-set](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/create-change-set.html) command example changes the CloudFormation stack name. The parameter --change-set-n is recognized as an abbreviation of --change-set-name, and the AWS CLI processes the command.

```
$ aws cloudformation create-change-set --stack-name my-stack {{--change-set-n}} my-change-set
```
When your abbreviation could be multiple commands, the parameter will not be recognized as an abbreviation.
The following [create-change-set](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/create-change-set.html) command example changes the CloudFormation stack name. The parameter --change-set- is not recognized as an abbreviation, as there are there are multiple parameters it could be an abbreviation of, such as --change-set-name and --change-set-type. Therefore the AWS CLI does not process the command.

## The AWS CLI processed a command with an incomplete parameter name (cont. 1)

```
$ aws cloudformation create-change-set --stack-name my-stack {{--change-set-}} my-change-set
```
Do not purposefully use parameter abbreviations. They are unreliable and are not backwards compatible. If any new parameters are added to a command that confuse your abbreviations, it will break your commands.
Additionally, if the parameter is a single-value argument, it can cause unexpected behavior with your commands. If multiple instances of a single-value argument is passed, only the last instance will run. In the following example, the parameter --filters is a single-valued argument. The parameters --filters and --filter are specified. The --filter parameter is an abbreviation of --filters. This cause two instances of --filters being applied and only the last --filter argument applies.

```
$ aws ec2 describe-vpc-peering-connections \
    {{--filters}} Name=tag:TagName,Values=VpcPeeringConnection \
    {{--filter}} Name=status-code,Values=active
```
Confirm you are using valid parameters before running a command to prevent unexpected behavior.
Back to top
