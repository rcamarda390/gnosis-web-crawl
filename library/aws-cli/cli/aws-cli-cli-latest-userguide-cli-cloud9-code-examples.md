---
title: "AWS Cloud9 examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloud9_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Cloud9 examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloud9-code-examples-2.md
---

# AWS Cloud9 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloud9_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Cloud9 examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with AWS Cloud9.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## create-environment-ec2

<a name="cloud9_CreateEnvironmentEc2_cli_topic"></a>

The following code example shows how to use create-environment-ec2.

AWS CLI
To create an AWS Cloud9 EC2 development environment
The following create-environment-ec2 example creates an AWS Cloud9 development environment with the specified settings, launches an Amazon Elastic Compute Cloud (Amazon EC2) instance, and then connects from the instance to the environment.

```
aws cloud9 create-environment-ec2 \
    --name {{my-demo-env}} \
    --description {{"My demonstration development environment."}} \
    --instance-type {{t2.micro}} \
    --image-id {{amazonlinux-2023-x86_64}} \
    --subnet-id {{subnet-1fab8aEX}} \
    --automatic-stop-time-minutes {{60}} \
    --owner-arn {{arn:aws:iam::123456789012:user/MyDemoUser}}
```
Output:

```
{
    "environmentId": "8a34f51ce1e04a08882f1e811bd706EX"
}
```
For more information, see [Creating an EC2 Environment](https://docs.aws.amazon.com/cloud9/latest/user-guide/create-environment-main.html) in the *AWS Cloud9 User Guide*.
+  For API details, see [CreateEnvironmentEc2](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloud9/create-environment-ec2.html) in *AWS CLI Command Reference*.

## create-environment-membership

<a name="cloud9_CreateEnvironmentMembership_cli_topic"></a>

The following code example shows how to use create-environment-membership.

AWS CLI
To add an environment member to an AWS Cloud9 development environment
The following create-environment-membership example adds the specified environment member to the specified AWS Cloud9 development environment.

```
aws cloud9 create-environment-membership \
    --environment-id {{8a34f51ce1e04a08882f1e811bd706EX}} \
    --user-arn {{arn:aws:iam::123456789012:user/AnotherDemoUser}} \
    --permissions {{read-write}}
```
Output:

```
{
    "membership": {
        "environmentId": "8a34f51ce1e04a08882f1e811bd706EX",
        "userId": "AIDAJ3LOROMOUXTBSU6EX",
        "userArn": "arn:aws:iam::123456789012:user/AnotherDemoUser",
        "permissions": "read-write"
    }
}
```
For more information, see [Working with shared environment in AWS Cloud9](https://docs.aws.amazon.com/cloud9/latest/user-guide/share-environment.html) in the *AWS Cloud9 User Guide*.
+  For API details, see [CreateEnvironmentMembership](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloud9/create-environment-membership.html) in *AWS CLI Command Reference*.

## delete-environment-membership

<a name="cloud9_DeleteEnvironmentMembership_cli_topic"></a>

The following code example shows how to use delete-environment-membership.

AWS CLI
To delete an environment member from an AWS Cloud9 development environment
The following delete-environment-membership example deletes the specified environment member from the specified AWS Cloud9 development environment.

```
aws cloud9 delete-environment-membership \
    --environment-id {{8a34f51ce1e04a08882f1e811bd706EX}} \
    --user-arn {{arn:aws:iam::123456789012:user/AnotherDemoUser}}
```
This command produces no output.
For more information, see [Remove another environment member](https://docs.aws.amazon.com/cloud9/latest/user-guide/share-environment-delete-member.html) in the *AWS Cloud9 User Guide*.
+  For API details, see [DeleteEnvironmentMembership](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloud9/delete-environment-membership.html) in *AWS CLI Command Reference*.
