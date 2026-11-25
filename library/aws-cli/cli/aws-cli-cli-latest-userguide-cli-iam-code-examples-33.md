---
title: "IAM examples using AWS CLI: list-access-keys"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use IAM examples using AWS CLI: list-access-keys."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-32.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-34.md
---

# IAM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use IAM examples using AWS CLI: list-access-keys.

## list-access-keys

<a name="iam_ListAccessKeys_cli_topic"></a>

The following code example shows how to use list-access-keys.

AWS CLI
To list the access key IDs for an IAM user
The following list-access-keys example lists the access keys IDs for the IAM user named Bob.

```
aws iam list-access-keys \
    --user-name {{Bob}}
```
Output:

```
{
    "AccessKeyMetadata": [
        {
            "UserName": "Bob",
            "Status": "Active",
            "CreateDate": "2013-06-04T18:17:34Z",
            "AccessKeyId": "AKIAIOSFODNN7EXAMPLE"
        },
        {
            "UserName": "Bob",
            "Status": "Inactive",
            "CreateDate": "2013-06-06T20:42:26Z",
            "AccessKeyId": "AKIAI44QH8DHBEXAMPLE"
        }
    ]
}
```
You cannot list the secret access keys for IAM users. If the secret access keys are lost, you must create new access keys using the create-access-keys command.
For more information, see [Managing access keys for IAM users](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_access-keys.html) in the *AWS IAM User Guide*.
+  For API details, see [ListAccessKeys](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/list-access-keys.html) in *AWS CLI Command Reference*.

## list-account-aliases

<a name="iam_ListAccountAliases_cli_topic"></a>

The following code example shows how to use list-account-aliases.

AWS CLI
To list account aliases
The following list-account-aliases example lists the aliases for the current account.

```
aws iam list-account-aliases
```
Output:

```
{
    "AccountAliases": [
    "mycompany"
    ]
}
```
For more information, see [Your AWS account ID and its alias](https://docs.aws.amazon.com/IAM/latest/UserGuide/console_account-alias.html) in the *AWS IAM User Guide*.
+  For API details, see [ListAccountAliases](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/list-account-aliases.html) in *AWS CLI Command Reference*.

## list-attached-group-policies

<a name="iam_ListAttachedGroupPolicies_cli_topic"></a>

The following code example shows how to use list-attached-group-policies.

AWS CLI
To list all managed policies that are attached to the specified group
The following list-attached-group-policies example returns the names and ARNs of the managed policies that are attached to the IAM group named Admins in the AWS account.

```
aws iam list-attached-group-policies \
    --group-name {{Admins}}
```
Output:

```
{
    "AttachedPolicies": [
        {
            "PolicyName": "AdministratorAccess",
            "PolicyArn": "arn:aws:iam::aws:policy/AdministratorAccess"
        },
        {
            "PolicyName": "SecurityAudit",
            "PolicyArn": "arn:aws:iam::aws:policy/SecurityAudit"
        }
    ],
    "IsTruncated": false
}
```
For more information, see [Policies and permissions in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html) in the *AWS IAM User Guide*.
+  For API details, see [ListAttachedGroupPolicies](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/list-attached-group-policies.html) in *AWS CLI Command Reference*.

## list-attached-role-policies

<a name="iam_ListAttachedRolePolicies_cli_topic"></a>

The following code example shows how to use list-attached-role-policies.

AWS CLI
To list all managed policies that are attached to the specified role
The following list-attached-role-policies example returns the names and ARNs of the managed policies attached to the IAM role named SecurityAuditRole in the AWS account.

```
aws iam list-attached-role-policies \
    --role-name {{SecurityAuditRole}}
```
Output:

```
{
    "AttachedPolicies": [
        {
            "PolicyName": "SecurityAudit",
            "PolicyArn": "arn:aws:iam::aws:policy/SecurityAudit"
        }
    ],
    "IsTruncated": false
}
```
For more information, see [Policies and permissions in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html) in the *AWS IAM User Guide*.
+  For API details, see [ListAttachedRolePolicies](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/list-attached-role-policies.html) in *AWS CLI Command Reference*.
