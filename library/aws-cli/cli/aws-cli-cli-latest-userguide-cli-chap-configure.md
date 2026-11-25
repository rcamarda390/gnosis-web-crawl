---
title: "Configuring settings for the AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-configure.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Configuring settings for the AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-configure-2.md
---

# Configuring settings for the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-configure.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuring settings for the AWS CLI.

This section explains how to configure the settings that the AWS Command Line Interface (AWS CLI) uses to interact with AWS. These include the following:
+ Credentials identify who is calling the API. Access credentials are used to encrypt the request to the AWS servers to confirm your identity and retrieve associated permissions policies. These permissions determine the actions you can perform. For information on setting up your credentials, see [Authentication and access credentials for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-authentication.md).
+ Other configuration details to tell the AWS CLI how to process requests, such as the default output format and the default AWS Region.

Note
AWS requires that all incoming requests are cryptographically signed. The AWS CLI does this for you. The "signature" includes a date/time stamp. Therefore, you must ensure that your computer's date and time are set correctly. If you don't, and the date/time in the signature is too far off of the date/time recognized by the AWS service, AWS rejects the request.

## Configuration and credentials precedence

<a name="configure-precedence"></a>

Credentials and configuration settings are located in multiple places, such as the system or user environment variables, local AWS configuration files, or explicitly declared on the command line as a parameter. Certain locations take precedence over others. The AWS CLI credentials and configuration settings take precedence in the following order:

1. [Command line options](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-options.md) – Overrides settings in any other location, such as the --region, --output, and --profile parameters.

1. [Environment variables](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-envvars.md) – You can store values in your system's environment variables.

1. [Assume role](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-role.md) – Assume the permissions of an IAM role through configuration or the [assume-role](https://docs.aws.amazon.com/cli/latest/reference/sts/assume-role.html) command.

1. [Assume role with web identity](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-role.md) – Assume the permissions of an IAM role using web identity through configuration or the [assume-role-with-web-identity](https://docs.aws.amazon.com/cli/latest/reference/sts/assume-role-with-web-identity.html) command.

1. [AWS IAM Identity Center](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md) – The IAM Identity Center configuration settings stored in the config file are updated when you run the aws configure sso command. Credentials are then authenticated when you run the aws sso login command. The config file is located at ~/.aws/config on Linux or macOS, or at C:\Users\{{USERNAME}}\.aws\config on Windows.

1. [Credentials file](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md) – The credentials and config file are updated when you run the command aws configure. The credentials file is located at ~/.aws/credentials on Linux or macOS, or at C:\Users\{{USERNAME}}\.aws\credentials on Windows.

1. [Custom process](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-sourcing-external.md) – Get your credentials from an external source.
