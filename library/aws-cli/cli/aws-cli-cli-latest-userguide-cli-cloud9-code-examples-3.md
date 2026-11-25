---
title: "AWS Cloud9 examples using AWS CLI: describe-environment-memberships (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloud9_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Cloud9 examples using AWS CLI: describe-environment-memberships (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloud9-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloud9-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloud9-code-examples-4.md
---

# AWS Cloud9 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloud9_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Cloud9 examples using AWS CLI: describe-environment-memberships (cont. 1).

## describe-environment-memberships (cont. 1)

```
{
    "memberships": [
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
Example 3: To get information about an environment member for multiple AWS Cloud9 development environments
The following describe-environment-memberships example gets information about the specified environment member for multiple AWS Cloud9 development environments.

```
aws cloud9 describe-environment-memberships \
    --user-arn {{arn:aws:iam::123456789012:user/MyDemoUser}}
```
Output:

```
{
    "memberships": [
        {
            "environmentId": "10a75714bd494714929e7f5ec4125aEX",
            "lastAccess": 1516213427.0,
            "userId": "AIDAJNUEDQAQWFELJDLEX",
            "userArn": "arn:aws:iam::123456789012:user/MyDemoUser",
            "permissions": "owner"
        },
        {
            "environmentId": "1980b80e5f584920801c09086667f0EX",
            "lastAccess": 1516144884.0,
            "userId": "AIDAJNUEDQAQWFELJDLEX",
            "userArn": "arn:aws:iam::123456789012:user/MyDemoUser",
            "permissions": "owner"
        }
    ]
}
```
For more information, see [Working with shared environment in AWS Cloud9](https://docs.aws.amazon.com/cloud9/latest/user-guide/share-environment.html) in the *AWS Cloud9 User Guide*.
+  For API details, see [DescribeEnvironmentMemberships](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloud9/describe-environment-memberships.html) in *AWS CLI Command Reference*.

## describe-environment-status

<a name="cloud9_DescribeEnvironmentStatus_cli_topic"></a>

The following code example shows how to use describe-environment-status.

AWS CLI
To get status information for an AWS Cloud9 development environment
The following describe-environment-status example gets status information for the specified AWS Cloud9 development environment.

```
aws cloud9 describe-environment-status \
    --environment-id {{685f892f431b45c2b28cb69eadcdb0EX}}
```
Output:

```
{
    "status": "ready",
    "message": "Environment is ready to use"
}
```
For more information, see [Working with environments in AWS Cloud9](https://docs.aws.amazon.com/cloud9/latest/user-guide/environments.html) in the *AWS Cloud9 User Guide*.
+  For API details, see [DescribeEnvironmentStatus](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloud9/describe-environment-status.html) in *AWS CLI Command Reference*.
