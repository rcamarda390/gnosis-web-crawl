---
title: "IAM examples using AWS CLI: put-group-policy"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use IAM examples using AWS CLI: put-group-policy."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-45.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-47.md
---

# IAM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use IAM examples using AWS CLI: put-group-policy.

## put-group-policy

<a name="iam_PutGroupPolicy_cli_topic"></a>

The following code example shows how to use put-group-policy.

AWS CLI
To add a policy to a group
The following put-group-policy example adds a policy to the IAM group named Admins.

```
aws iam put-group-policy \
    --group-name {{Admins}} \
    --policy-document {{file://AdminPolicy.json}} \
    --policy-name {{AdminRoot}}
```
Contents of AdminPolicy.json:

```
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "*",
            "Resource": "*"
        }
    ]
}
```
This command produces no output.
The policy is defined as a JSON document in the *AdminPolicy.json* file. (The file name and extension do not have significance.)
For more information, see [Managing IAM policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage.html) in the *AWS IAM User Guide*.
+  For API details, see [PutGroupPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/put-group-policy.html) in *AWS CLI Command Reference*.

## put-role-permissions-boundary

<a name="iam_PutRolePermissionsBoundary_cli_topic"></a>

The following code example shows how to use put-role-permissions-boundary.

AWS CLI
Example 1: To apply a permissions boundary based on a custom policy to an IAM role
The following put-role-permissions-boundary example applies the custom policy named intern-boundary as the permissions boundary for the specified IAM role.

```
aws iam put-role-permissions-boundary \
    --permissions-boundary {{arn:aws:iam::123456789012:policy/intern-boundary}} \
    --role-name {{lambda-application-role}}
```
This command produces no output.
Example 2: To apply a permissions boundary based on an AWS managed policy to an IAM role
The following put-role-permissions-boundary example applies the AWS managed PowerUserAccess policy as the permissions boundary for the specified IAM role.

```
aws iam put-role-permissions-boundary \
    --permissions-boundary {{arn:aws:iam::aws:policy/PowerUserAccess}} \
    --role-name {{x-account-admin}}
```
This command produces no output.
For more information, see [IAM role management](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_manage.html) in the *AWS IAM User Guide*.
+  For API details, see [PutRolePermissionsBoundary](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/put-role-permissions-boundary.html) in *AWS CLI Command Reference*.

## put-role-policy

<a name="iam_PutRolePolicy_cli_topic"></a>

The following code example shows how to use put-role-policy.

AWS CLI
To attach a permissions policy to an IAM role
The following put-role-policy example adds a permissions policy to the role named Test-Role.

```
aws iam put-role-policy \
    --role-name {{Test-Role}} \
    --policy-name {{ExamplePolicy}} \
    --policy-document {{file://AdminPolicy.json}}
```
Contents of AdminPolicy.json:

```
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "*",
            "Resource": "*"
        }
    ]
}
```
This command produces no output.
The policy is defined as a JSON document in the *AdminPolicy.json* file. (The file name and extension do not have significance.)
To attach a trust policy to a role, use the update-assume-role-policy command.
For more information, see [IAM role management](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_manage.html) in the *AWS IAM User Guide*.
+  For API details, see [PutRolePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/put-role-policy.html) in *AWS CLI Command Reference*.
