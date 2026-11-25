---
title: "IAM examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use IAM examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-2.md
---

# IAM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use IAM examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with IAM.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## add-client-id-to-open-id-connect-provider

<a name="iam_AddClientIdToOpenIdConnectProvider_cli_topic"></a>

The following code example shows how to use add-client-id-to-open-id-connect-provider.

AWS CLI
To add a client ID (audience) to an Open-ID Connect (OIDC) provider
The following add-client-id-to-open-id-connect-provider example adds the client ID my-application-ID to the OIDC provider named server.example.com.

```
aws iam add-client-id-to-open-id-connect-provider \
    --client-id {{my-application-ID}} \
    --open-id-connect-provider-arn {{arn:aws:iam::123456789012:oidc-provider/server.example.com}}
```
This command produces no output.
To create an OIDC provider, use the create-open-id-connect-provider command.
For more information, see [Creating OpenID Connect (OIDC) identity providers](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_create_oidc.html) in the *AWS IAM User Guide*.
+  For API details, see [AddClientIdToOpenIdConnectProvider](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/add-client-id-to-open-id-connect-provider.html) in *AWS CLI Command Reference*.

## add-role-to-instance-profile

<a name="iam_AddRoleToInstanceProfile_cli_topic"></a>

The following code example shows how to use add-role-to-instance-profile.

AWS CLI
To add a role to an instance profile
The following add-role-to-instance-profile example adds the role named S3Access to the instance profile named Webserver.

```
aws iam add-role-to-instance-profile \
    --role-name {{S3Access}} \
    --instance-profile-name {{Webserver}}
```
This command produces no output.
To create an instance profile, use the create-instance-profile command.
For more information, see [Using an IAM role to grant permissions to applications running on Amazon EC2 instances](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-ec2.html) in the *AWS IAM User Guide*.
+  For API details, see [AddRoleToInstanceProfile](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/add-role-to-instance-profile.html) in *AWS CLI Command Reference*.

## add-user-to-group

<a name="iam_AddUserToGroup_cli_topic"></a>

The following code example shows how to use add-user-to-group.

AWS CLI
To add a user to an IAM group
The following add-user-to-group example adds an IAM user named Bob to the IAM group named Admins.

```
aws iam add-user-to-group \
    --user-name {{Bob}} \
    --group-name {{Admins}}
```
This command produces no output.
For more information, see [Adding and removing users in an IAM user group](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_groups_manage_add-remove-users.html) in the *AWS IAM User Guide*.
+  For API details, see [AddUserToGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/add-user-to-group.html) in *AWS CLI Command Reference*.
