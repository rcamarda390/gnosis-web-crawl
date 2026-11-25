---
title: "IAM examples using AWS CLI: detach-role-policy"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use IAM examples using AWS CLI: detach-role-policy."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-17.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-19.md
---

# IAM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use IAM examples using AWS CLI: detach-role-policy.

## detach-role-policy

<a name="iam_DetachRolePolicy_cli_topic"></a>

The following code example shows how to use detach-role-policy.

AWS CLI
To detach a policy from a role
The following detach-role-policy example removes the managed policy with the ARN arn:aws:iam::123456789012:policy/FederatedTesterAccessPolicy from the role called FedTesterRole.

```
aws iam detach-role-policy \
    --role-name {{FedTesterRole}} \
    --policy-arn {{arn:aws:iam::123456789012:policy/FederatedTesterAccessPolicy}}
```
This command produces no output.
For more information, see [IAM role management](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_manage.html) in the *AWS IAM User Guide*.
+  For API details, see [DetachRolePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/detach-role-policy.html) in *AWS CLI Command Reference*.

## detach-user-policy

<a name="iam_DetachUserPolicy_cli_topic"></a>

The following code example shows how to use detach-user-policy.

AWS CLI
To detach a policy from a user
The following detach-user-policy example removes the managed policy with the ARN arn:aws:iam::123456789012:policy/TesterPolicy from the user Bob.

```
aws iam detach-user-policy \
    --user-name {{Bob}} \
    --policy-arn {{arn:aws:iam::123456789012:policy/TesterPolicy}}
```
This command produces no output.
For more information, see [Changing permissions for an IAM user](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users_change-permissions.html) in the *AWS IAM User Guide*.
+  For API details, see [DetachUserPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/detach-user-policy.html) in *AWS CLI Command Reference*.

## disable-organizations-root-credentials-management

<a name="iam_DisableOrganizationsRootCredentialsManagement_cli_topic"></a>

The following code example shows how to use disable-organizations-root-credentials-management.

AWS CLI
To disable the RootCredentialsManagement feature in your organization
The following disable-organizations-root-credentials-management example disables the management of privileged root user credentials across member accounts in your organization.

```
aws iam disable-organizations-root-credentials-management
```
Output:

```
{
    "EnabledFeatures": [
        "RootSessions"
    ],
    "OrganizationId": "o-aa111bb222"
}
```
For more information, see [Centralize root access for member accounts](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-enable-root-access.html) in the *AWS IAM User Guide*.g
+  For API details, see [DisableOrganizationsRootCredentialsManagement](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/disable-organizations-root-credentials-management.html) in *AWS CLI Command Reference*.

## disable-organizations-root-sessions

<a name="iam_DisableOrganizationsRootSessions_cli_topic"></a>

The following code example shows how to use disable-organizations-root-sessions.

AWS CLI
To disable the RootSessions feature in your organization
The following disable-organizations-root-sessions example disables root user sessions for privileged tasks across member accounts in your organization.

```
aws iam disable-organizations-root-sessions
```
Output:

```
{
    "EnabledFeatures": [
        "RootCredentialsManagement"
    ],
    "OrganizationId": "o-aa111bb222"
}
```
For more information, see [Centralize root access for member accounts](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-enable-root-access.html) in the *AWS IAM User Guide*.
+  For API details, see [DisableOrganizationsRootSessions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/disable-organizations-root-sessions.html) in *AWS CLI Command Reference*.
