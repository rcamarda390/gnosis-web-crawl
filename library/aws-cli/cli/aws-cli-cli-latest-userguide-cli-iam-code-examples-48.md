---
title: "IAM examples using AWS CLI: remove-role-from-instance-profile"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use IAM examples using AWS CLI: remove-role-from-instance-profile."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-47.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-49.md
---

# IAM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use IAM examples using AWS CLI: remove-role-from-instance-profile.

## remove-role-from-instance-profile

<a name="iam_RemoveRoleFromInstanceProfile_cli_topic"></a>

The following code example shows how to use remove-role-from-instance-profile.

AWS CLI
To remove a role from an instance profile
The following remove-role-from-instance-profile example removes the role named Test-Role from the instance profile named ExampleInstanceProfile.

```
aws iam remove-role-from-instance-profile \
    --instance-profile-name {{ExampleInstanceProfile}} \
    --role-name {{Test-Role}}
```
This command produces no output.
For more information, see [Using instance profiles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-ec2_instance-profiles.html) in the *AWS IAM User Guide*.
+  For API details, see [RemoveRoleFromInstanceProfile](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/remove-role-from-instance-profile.html) in *AWS CLI Command Reference*.

## remove-user-from-group

<a name="iam_RemoveUserFromGroup_cli_topic"></a>

The following code example shows how to use remove-user-from-group.

AWS CLI
To remove a user from an IAM group
The following remove-user-from-group example removes the user named Bob from the IAM group named Admins.

```
aws iam remove-user-from-group \
    --user-name {{Bob}} \
    --group-name {{Admins}}
```
This command produces no output.
For more information, see [Adding and removing users in an IAM user group](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_groups_manage_add-remove-users.html) in the *AWS IAM User Guide*.
+  For API details, see [RemoveUserFromGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/remove-user-from-group.html) in *AWS CLI Command Reference*.

## reset-service-specific-credential

<a name="iam_ResetServiceSpecificCredential_cli_topic"></a>

The following code example shows how to use reset-service-specific-credential.

AWS CLI
Example 1: To reset the password for a service-specific credential attached to the user making the request
The following reset-service-specific-credential example generates a new cryptographically strong password for the specified service-specific credential attached to the user making the request.

```
aws iam reset-service-specific-credential \
    --service-specific-credential-id {{ACCAEXAMPLE123EXAMPLE}}
```
Output:

```
{
    "ServiceSpecificCredential": {
        "CreateDate": "2019-04-18T20:45:36+00:00",
        "ServiceName": "codecommit.amazonaws.com",
        "ServiceUserName": "sofia-at-123456789012",
        "ServicePassword": "+oaFsNk7tLco+C/obP9GhhcOzGcKOayTmE3LnAmAmH4=",
        "ServiceSpecificCredentialId": "ACCAEXAMPLE123EXAMPLE",
        "UserName": "sofia",
        "Status": "Active"
    }
}
```
Example 2: To reset the password for a service-specific credential attached to a specified user
The following reset-service-specific-credential example generates a new cryptographically strong password for a service-specific credential attached to the specified user.

```
aws iam reset-service-specific-credential \
    --user-name {{sofia}} \
    --service-specific-credential-id {{ACCAEXAMPLE123EXAMPLE}}
```
Output:

## reset-service-specific-credential (cont. 1)

```
{
    "ServiceSpecificCredential": {
        "CreateDate": "2019-04-18T20:45:36+00:00",
        "ServiceName": "codecommit.amazonaws.com",
        "ServiceUserName": "sofia-at-123456789012",
        "ServicePassword": "+oaFsNk7tLco+C/obP9GhhcOzGcKOayTmE3LnAmAmH4=",
        "ServiceSpecificCredentialId": "ACCAEXAMPLE123EXAMPLE",
        "UserName": "sofia",
        "Status": "Active"
    }
}
```
For more information, see [Create Git credentials for HTTPS connections to CodeCommit](https://docs.aws.amazon.com/codecommit/latest/userguide/setting-up-gc.html#setting-up-gc-iam) in the *AWS CodeCommit User Guide*.
+  For API details, see [ResetServiceSpecificCredential](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/reset-service-specific-credential.html) in *AWS CLI Command Reference*.
