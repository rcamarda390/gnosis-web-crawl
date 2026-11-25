---
title: "IAM examples using AWS CLI: update-access-key"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use IAM examples using AWS CLI: update-access-key."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-54.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-56.md
---

# IAM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use IAM examples using AWS CLI: update-access-key.

## update-access-key

<a name="iam_UpdateAccessKey_cli_topic"></a>

The following code example shows how to use update-access-key.

AWS CLI
To activate or deactivate an access key for an IAM user
The following update-access-key example deactivates the specified access key (access key ID and secret access key) for the IAM user named Bob.

```
aws iam update-access-key \
    --access-key-id {{AKIAIOSFODNN7EXAMPLE}} \
    --status {{Inactive}} \
    --user-name {{Bob}}
```
This command produces no output.
Deactivating the key means that it cannot be used for programmatic access to AWS. However, the key is still available and can be reactivated.
For more information, see [Managing access keys for IAM users](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_access-keys.html) in the *AWS IAM User Guide*.
+  For API details, see [UpdateAccessKey](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/update-access-key.html) in *AWS CLI Command Reference*.

## update-account-password-policy

<a name="iam_UpdateAccountPasswordPolicy_cli_topic"></a>

The following code example shows how to use update-account-password-policy.

AWS CLI
To set or change the current account password policy
The following update-account-password-policy example sets the password policy to require a minimum length of eight characters and to require one or more numbers in the password.

```
aws iam update-account-password-policy \
    --minimum-password-length {{8}} \
    --require-numbers
```
This command produces no output.
Changes to an account's password policy affect any new passwords that are created for IAM users in the account. Password policy changes do not affect existing passwords.
For more information, see [Setting an account password policy for IAM users](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_passwords_account-policy.html) in the *AWS IAM User Guide*.
+  For API details, see [UpdateAccountPasswordPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/update-account-password-policy.html) in *AWS CLI Command Reference*.

## update-assume-role-policy

<a name="iam_UpdateAssumeRolePolicy_cli_topic"></a>

The following code example shows how to use update-assume-role-policy.

AWS CLI
To update the trust policy for an IAM role
The following update-assume-role-policy example updates the trust policy for the role named Test-Role.

```
aws iam update-assume-role-policy \
    --role-name {{Test-Role}} \
    --policy-document {{file://Test-Role-Trust-Policy.json}}
```
Contents of Test-Role-Trust-Policy.json:

```
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "Statement1",
            "Effect": "Allow",
            "Principal": {
                "AWS": "arn:aws:iam::123456789012:root"
            },
            "Action": "sts:AssumeRole"
        }
    ]
}
```
This command produces no output.
The trust policy is defined as a JSON document in the *Test-Role-Trust-Policy.json* file. (The file name and extension do not have significance.) The trust policy must specify a principal.
To update the permissions policy for a role, use the put-role-policy command.
For more information, see [Creating IAM roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create.html) in the *AWS IAM User Guide*.
+  For API details, see [UpdateAssumeRolePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/update-assume-role-policy.html) in *AWS CLI Command Reference*.

## update-group

<a name="iam_UpdateGroup_cli_topic"></a>

The following code example shows how to use update-group.

AWS CLI
To rename an IAM group
The following update-group example changes the name of the IAM group Test to Test-1.

```
aws iam update-group \
    --group-name {{Test}} \
    --new-group-name {{Test-1}}
```
This command produces no output.
For more information, see [Renaming an IAM user group](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_groups_manage_rename.html) in the *AWS IAM User Guide*.
+  For API details, see [UpdateGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/update-group.html) in *AWS CLI Command Reference*.
