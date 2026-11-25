---
title: "IAM examples using AWS CLI: delete-user-permissions-boundary"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use IAM examples using AWS CLI: delete-user-permissions-boundary."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-16.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-18.md
---

# IAM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use IAM examples using AWS CLI: delete-user-permissions-boundary.

## delete-user-permissions-boundary

<a name="iam_DeleteUserPermissionsBoundary_cli_topic"></a>

The following code example shows how to use delete-user-permissions-boundary.

AWS CLI
To delete a permissions boundary from an IAM user
The following delete-user-permissions-boundary example deletes the permissions boundary attached to the IAM user named intern. To apply a permissions boundary to a user, use the put-user-permissions-boundary command.

```
aws iam delete-user-permissions-boundary \
    --user-name {{intern}}
```
This command produces no output.
For more information, see [Policies and permissions in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html) in the *AWS IAM User Guide*.
+  For API details, see [DeleteUserPermissionsBoundary](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/delete-user-permissions-boundary.html) in *AWS CLI Command Reference*.

## delete-user-policy

<a name="iam_DeleteUserPolicy_cli_topic"></a>

The following code example shows how to use delete-user-policy.

AWS CLI
To remove a policy from an IAM user
The following delete-user-policy example removes the specified policy from the IAM user named Bob.

```
aws iam delete-user-policy \
    --user-name {{Bob}} \
    --policy-name {{ExamplePolicy}}
```
This command produces no output.
To get a list of policies for an IAM user, use the list-user-policies command.
For more information, see [Creating an IAM user in your AWS account](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users_create.html) in the *AWS IAM User Guide*.
+  For API details, see [DeleteUserPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/delete-user-policy.html) in *AWS CLI Command Reference*.

## delete-user

<a name="iam_DeleteUser_cli_topic"></a>

The following code example shows how to use delete-user.

AWS CLI
To delete an IAM user
The following delete-user example removes the IAM user named Bob from the current account.

```
aws iam delete-user \
    --user-name {{Bob}}
```
This command produces no output.
For more information, see [Deleting an IAM user](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users_manage.html) in the *AWS IAM User Guide*.
+  For API details, see [DeleteUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/delete-user.html) in *AWS CLI Command Reference*.

## delete-virtual-mfa-device

<a name="iam_DeleteVirtualMfaDevice_cli_topic"></a>

The following code example shows how to use delete-virtual-mfa-device.

AWS CLI
To remove a virtual MFA device
The following delete-virtual-mfa-device example removes the specified MFA device from the current account.

```
aws iam delete-virtual-mfa-device \
    --serial-number {{arn:aws:iam::123456789012:mfa/MFATest}}
```
This command produces no output.
For more information, see [Deactivating MFA devices](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_disable.html) in the *AWS IAM User Guide*.
+  For API details, see [DeleteVirtualMfaDevice](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/delete-virtual-mfa-device.html) in *AWS CLI Command Reference*.

## detach-group-policy

<a name="iam_DetachGroupPolicy_cli_topic"></a>

The following code example shows how to use detach-group-policy.

AWS CLI
To detach a policy from a group
The following detach-group-policy example removes the managed policy with the ARN arn:aws:iam::123456789012:policy/TesterAccessPolicy from the group called Testers.

```
aws iam detach-group-policy \
    --group-name {{Testers}} \
    --policy-arn {{arn:aws:iam::123456789012:policy/TesterAccessPolicy}}
```
This command produces no output.
For more information, see [Managing IAM user groups](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_groups_manage.html) in the *AWS IAM User Guide*.
+  For API details, see [DetachGroupPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/detach-group-policy.html) in *AWS CLI Command Reference*.
