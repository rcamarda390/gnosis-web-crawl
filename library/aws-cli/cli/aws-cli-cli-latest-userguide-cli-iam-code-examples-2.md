---
title: "IAM examples using AWS CLI: attach-group-policy"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use IAM examples using AWS CLI: attach-group-policy."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-3.md
---

# IAM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use IAM examples using AWS CLI: attach-group-policy.

## attach-group-policy

<a name="iam_AttachGroupPolicy_cli_topic"></a>

The following code example shows how to use attach-group-policy.

AWS CLI
To attach a managed policy to an IAM group
The following attach-group-policy example attaches the AWS managed policy named ReadOnlyAccess to the IAM group named Finance.

```
aws iam attach-group-policy \
    --policy-arn {{arn:aws:iam::aws:policy/ReadOnlyAccess}} \
    --group-name {{Finance}}
```
This command produces no output.
For more information, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html) in the *AWS IAM User Guide*.
+  For API details, see [AttachGroupPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/attach-group-policy.html) in *AWS CLI Command Reference*.

## attach-role-policy

<a name="iam_AttachRolePolicy_cli_topic"></a>

The following code example shows how to use attach-role-policy.

AWS CLI
To attach a managed policy to an IAM role
The following attach-role-policy example attaches the AWS managed policy named ReadOnlyAccess to the IAM role named ReadOnlyRole.

```
aws iam attach-role-policy \
    --policy-arn {{arn:aws:iam::aws:policy/ReadOnlyAccess}} \
    --role-name {{ReadOnlyRole}}
```
This command produces no output.
For more information, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html) in the *AWS IAM User Guide*.
+  For API details, see [AttachRolePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/attach-role-policy.html) in *AWS CLI Command Reference*.

## attach-user-policy

<a name="iam_AttachUserPolicy_cli_topic"></a>

The following code example shows how to use attach-user-policy.

AWS CLI
To attach a managed policy to an IAM user
The following attach-user-policy example attaches the AWS managed policy named AdministratorAccess to the IAM user named Alice.

```
aws iam attach-user-policy \
    --policy-arn {{arn:aws:iam::aws:policy/AdministratorAccess}} \
    --user-name {{Alice}}
```
This command produces no output.
For more information, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html) in the *AWS IAM User Guide*.
+  For API details, see [AttachUserPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/attach-user-policy.html) in *AWS CLI Command Reference*.
