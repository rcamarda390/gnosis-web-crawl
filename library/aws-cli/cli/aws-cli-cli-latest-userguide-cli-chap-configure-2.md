---
title: "Configuring settings for the AWS CLI: Configuration and credentials precedence (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-configure.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Configuring settings for the AWS CLI: Configuration and credentials precedence (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-configure.md
---

# Configuring settings for the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-configure.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuring settings for the AWS CLI: Configuration and credentials precedence (cont. 1).

## Configuration and credentials precedence (cont. 1)

1. [Configuration file](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md) – The credentials and config file are updated when you run the command aws configure. The config file is located at ~/.aws/config on Linux or macOS, or at C:\Users\{{USERNAME}}\.aws\config on Windows.

1. [Container credentials](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-iam-roles.html) – You can associate an IAM role with each of your Amazon Elastic Container Service (Amazon ECS) task definitions. Temporary credentials for that role are then available to that task's containers. For more information, see [IAM Roles for Tasks](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-iam-roles.html) in the *Amazon Elastic Container Service Developer Guide*.

1. [Amazon EC2 instance profile credentials](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/iam-roles-for-amazon-ec2.html) – You can associate an IAM role with each of your Amazon Elastic Compute Cloud (Amazon EC2) instances. Temporary credentials for that role are then available to code running in the instance. The credentials are delivered through the Amazon EC2 metadata service. For more information, see [IAM Roles for Amazon EC2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/iam-roles-for-amazon-ec2.html) in the *Amazon EC2 User Guide* and [Using Instance Profiles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-ec2_instance-profiles.html) in the *IAM User Guide*.

## Additional topics in this section

<a name="configure-topics"></a>
+ [Configuration and credential file settings in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md)
+ [Configuring environment variables for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-envvars.md)
+ [Command line options in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-options.md)
+ [Configuring command completion in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-completion.md)
+ [AWS CLI retries in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-retries.md)
+ [Using an HTTP proxy for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-proxy.md)
