---
title: "AWS Cloud9 examples using AWS CLI: delete-environment"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloud9_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Cloud9 examples using AWS CLI: delete-environment."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloud9-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloud9-code-examples-3.md
---

# AWS Cloud9 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloud9_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Cloud9 examples using AWS CLI: delete-environment.

## delete-environment

<a name="cloud9_DeleteEnvironment_cli_topic"></a>

The following code example shows how to use delete-environment.

AWS CLI
To delete an AWS Cloud9 development environment
The following delete-environment example deletes the specified AWS Cloud9 development environment. If an Amazon EC2 instance is connected to the environment, this example also terminates the instance.

```
aws cloud9 delete-environment \
    --environment-id {{8a34f51ce1e04a08882f1e811bd706EX}}
```
This command produces no output.
For more information, see [Deleting an environment in AWS Cloud9](https://docs.aws.amazon.com/cloud9/latest/user-guide/delete-environment.html) in the *AWS Cloud9 User Guide*.
+  For API details, see [DeleteEnvironment](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloud9/delete-environment.html) in *AWS CLI Command Reference*.

## describe-environment-memberships

<a name="cloud9_DescribeEnvironmentMemberships_cli_topic"></a>

The following code example shows how to use describe-environment-memberships.

AWS CLI
Example 1: To get information about environment members for an AWS Cloud9 development environment
The following describe-environment-memberships example gets information about environment members for the specified AWS Cloud9 development environment.

```
aws cloud9 describe-environment-memberships \
    --environment-id {{8a34f51ce1e04a08882f1e811bd706EX}}
```
Output:

```
{
    "memberships": [
        {
            "environmentId": "8a34f51ce1e04a08882f1e811bd706EX",
            "userId": "AIDAJ3LOROMOUXTBSU6EX",
            "userArn": "arn:aws:iam::123456789012:user/AnotherDemoUser",
            "permissions": "read-write"
        },
        {
            "environmentId": "8a34f51ce1e04a08882f1e811bd706EX",
            "userId": "AIDAJNUEDQAQWFELJDLEX",
            "userArn": "arn:aws:iam::123456789012:user/MyDemoUser",
            "permissions": "owner"
        }
    ]
}
```
For more information, see [Working with shared environment in AWS Cloud9](https://docs.aws.amazon.com/cloud9/latest/user-guide/share-environment.html) in the *AWS Cloud9 User Guide*.
Example 2: To get information about the owner of an AWS Cloud9 development environment
The following describe-environment-memberships example gets information about the owner of the specified AWS Cloud9 development environment.

```
aws cloud9 describe-environment-memberships \
    --environment-id {{8a34f51ce1e04a08882f1e811bd706EX}} \
    --permissions {{owner}}
```
Output:
