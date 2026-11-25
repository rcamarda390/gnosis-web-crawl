---
title: "IAM examples using AWS CLI: delete-account-password-policy"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use IAM examples using AWS CLI: delete-account-password-policy."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-12.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-14.md
---

# IAM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use IAM examples using AWS CLI: delete-account-password-policy.

## delete-account-password-policy

<a name="iam_DeleteAccountPasswordPolicy_cli_topic"></a>

The following code example shows how to use delete-account-password-policy.

AWS CLI
To delete the current account password policy
The following delete-account-password-policy example removes the password policy for the current account.

```
aws iam delete-account-password-policy
```
This command produces no output.
For more information, see [Setting an account password policy for IAM users](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_passwords_account-policy.html) in the *AWS IAM User Guide*.
+  For API details, see [DeleteAccountPasswordPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/delete-account-password-policy.html) in *AWS CLI Command Reference*.

## delete-group-policy

<a name="iam_DeleteGroupPolicy_cli_topic"></a>

The following code example shows how to use delete-group-policy.

AWS CLI
To delete a policy from an IAM group
The following delete-group-policy example deletes the policy named ExamplePolicy from the group named Admins.

```
aws iam delete-group-policy \
    --group-name {{Admins}} \
    --policy-name {{ExamplePolicy}}
```
This command produces no output.
To see the policies attached to a group, use the list-group-policies command.
For more information, see [Managing IAM policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage.html) in the *AWS IAM User Guide*.
+  For API details, see [DeleteGroupPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/delete-group-policy.html) in *AWS CLI Command Reference*.

## delete-group

<a name="iam_DeleteGroup_cli_topic"></a>

The following code example shows how to use delete-group.

AWS CLI
To delete an IAM group
The following delete-group example deletes an IAM group named MyTestGroup.

```
aws iam delete-group \
    --group-name {{MyTestGroup}}
```
This command produces no output.
For more information, see [Deleting an IAM user group](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_groups_manage_delete.html) in the *AWS IAM User Guide*.
+  For API details, see [DeleteGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/delete-group.html) in *AWS CLI Command Reference*.

## delete-instance-profile

<a name="iam_DeleteInstanceProfile_cli_topic"></a>

The following code example shows how to use delete-instance-profile.

AWS CLI
To delete an instance profile
The following delete-instance-profile example deletes the instance profile named ExampleInstanceProfile.

```
aws iam delete-instance-profile \
    --instance-profile-name {{ExampleInstanceProfile}}
```
This command produces no output.
For more information, see [Using instance profiles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-ec2_instance-profiles.html) in the *AWS IAM User Guide*.
+  For API details, see [DeleteInstanceProfile](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/delete-instance-profile.html) in *AWS CLI Command Reference*.

## delete-login-profile

<a name="iam_DeleteLoginProfile_cli_topic"></a>

The following code example shows how to use delete-login-profile.

AWS CLI
To delete a password for an IAM user
The following delete-login-profile example deletes the password for the IAM user named Bob.

```
aws iam delete-login-profile \
    --user-name {{Bob}}
```
This command produces no output.
For more information, see [Managing passwords for IAM users](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_passwords_admin-change-user.html) in the *AWS IAM User Guide*.
+  For API details, see [DeleteLoginProfile](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/delete-login-profile.html) in *AWS CLI Command Reference*.
