---
title: "Authentication and access credentials for the AWS CLI: Configuration and credential precedence"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-authentication.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Authentication and access credentials for the AWS CLI: Configuration and credential precedence."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-authentication.md
---

# Authentication and access credentials for the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-authentication.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Authentication and access credentials for the AWS CLI: Configuration and credential precedence.

## Configuration and credential precedence

<a name="cli-chap-authentication-precedence"></a>

Credentials and configuration settings are located in multiple places, such as the system or user environment variables, local AWS configuration files, or explicitly declared on the command line as a parameter. Certain authentication take precedence over others. The AWS CLI authentication settings take precedence in the following order:

1. [Command line options](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-options.md) – Overrides settings in any other location, such as the --region, --output, and --profile parameters.

1. [Environment variables](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-envvars.md) – You can store values in your system's environment variables.

1. [Assume role](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-role.md) – Assume the permissions of an IAM role through configuration or the [assume-role](https://docs.aws.amazon.com/cli/latest/reference/sts/assume-role.html) command.

1. [Assume role with web identity](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-role.md) – Assume the permissions of an IAM role using web identity through configuration or the [assume-role-with-web-identity](https://docs.aws.amazon.com/cli/latest/reference/sts/assume-role-with-web-identity.html) command.

1. [AWS IAM Identity Center](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md) – The IAM Identity Center configuration settings stored in the config file are updated when you run the aws configure sso command. Credentials are then authenticated when you run the aws sso login command. The config file is located at ~/.aws/config on Linux or macOS, or at C:\Users\{{USERNAME}}\.aws\config on Windows.

1. [Credentials file](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md) – The credentials and config file are updated when you run the command aws configure. The credentials file is located at ~/.aws/credentials on Linux or macOS, or at C:\Users\{{USERNAME}}\.aws\credentials on Windows.

1. [Custom process](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-sourcing-external.md) – Get your credentials from an external source.

## Configuration and credential precedence (cont. 1)

1. [Configuration file](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md) – The credentials and config file are updated when you run the command aws configure. The config file is located at ~/.aws/config on Linux or macOS, or at C:\Users\{{USERNAME}}\.aws\config on Windows.

1. [Container credentials](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-iam-roles.html) – You can associate an IAM role with each of your Amazon Elastic Container Service (Amazon ECS) task definitions. Temporary credentials for that role are then available to that task's containers. For more information, see [IAM Roles for Tasks](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-iam-roles.html) in the *Amazon Elastic Container Service Developer Guide*.

1. [Amazon EC2 instance profile credentials](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/iam-roles-for-amazon-ec2.html) – You can associate an IAM role with each of your Amazon Elastic Compute Cloud (Amazon EC2) instances. Temporary credentials for that role are then available to code running in the instance. The credentials are delivered through the Amazon EC2 metadata service. For more information, see [IAM Roles for Amazon EC2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/iam-roles-for-amazon-ec2.html) in the *Amazon EC2 User Guide* and [Using Instance Profiles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-ec2_instance-profiles.html) in the *IAM User Guide*.

## Additional topics in this section

<a name="cli-chap-authentication-topics"></a>
+ [Configuring IAM Identity Center authentication with the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-sso.md)
+ [Authenticating with short-term credentials for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-authentication-short-term.md)
+ [Using an IAM role in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-role.md)
+ [Authenticating using IAM user credentials for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-authentication-user.md)
+ [Using Amazon EC2 instance metadata as credentials in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-metadata.md)
+ [Sourcing credentials with an external process in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-sourcing-external.md)
