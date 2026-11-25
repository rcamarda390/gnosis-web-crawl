---
title: "IAM examples using AWS CLI: delete-role"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use IAM examples using AWS CLI: delete-role."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-14.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-16.md
---

# IAM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use IAM examples using AWS CLI: delete-role.

## delete-role

<a name="iam_DeleteRole_cli_topic"></a>

The following code example shows how to use delete-role.

AWS CLI
To delete an IAM role
The following delete-role example removes the role named Test-Role.

```
aws iam delete-role \
    --role-name {{Test-Role}}
```
This command produces no output.
Before you can delete a role, you must remove the role from any instance profile (remove-role-from-instance-profile), detach any managed policies (detach-role-policy) and delete any inline policies that are attached to the role (delete-role-policy).
For more information, see [Creating IAM roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create.html) and [Using instance profiles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-ec2_instance-profiles.html) in the *AWS IAM User Guide*.
+  For API details, see [DeleteRole](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/delete-role.html) in *AWS CLI Command Reference*.

## delete-saml-provider

<a name="iam_DeleteSAMLProvider_cli_topic"></a>

The following code example shows how to use delete-saml-provider.

AWS CLI
To delete a SAML provider
The following delete-saml-provider example deletes the IAM SAML 2.0 provider whose ARN is arn:aws:iam::123456789012:saml-provider/SAMLADFSProvider.

```
aws iam delete-saml-provider \
    --saml-provider-arn {{arn:aws:iam::123456789012:saml-provider/SAMLADFSProvider}}
```
This command produces no output.
For more information, see [Creating IAM SAML identity providers](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_create_saml.html) in the *AWS IAM User Guide*.
+  For API details, see [DeleteSAMLProvider](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/delete-saml-provider.html) in *AWS CLI Command Reference*.

## delete-server-certificate

<a name="iam_DeleteServerCertificate_cli_topic"></a>

The following code example shows how to use delete-server-certificate.

AWS CLI
To delete a server certificate from your AWS account
The following delete-server-certificate example removes the specified server certificate from your AWS account.

```
aws iam delete-server-certificate \
    --server-certificate-name {{myUpdatedServerCertificate}}
```
This command produces no output.
To list the server certificates available in your AWS account, use the list-server-certificates command.
For more information, see [Managing server certificates in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_server-certs.html) in the *AWS IAM User Guide*.
+  For API details, see [DeleteServerCertificate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/delete-server-certificate.html) in *AWS CLI Command Reference*.

## delete-service-linked-role

<a name="iam_DeleteServiceLinkedRole_cli_topic"></a>

The following code example shows how to use delete-service-linked-role.

AWS CLI
To delete a service-linked role
The following delete-service-linked-role example deletes the specified service-linked role that you no longer need. The deletion happens asynchronously. You can check the status of the deletion and confirm when it is done by using the get-service-linked-role-deletion-status command.

```
aws iam delete-service-linked-role \
    --role-name {{AWSServiceRoleForLexBots}}
```
Output:

```
{
    "DeletionTaskId": "task/aws-service-role/lex.amazonaws.com/AWSServiceRoleForLexBots/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Using service-linked roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/using-service-linked-roles.html) in the *AWS IAM User Guide*.
+  For API details, see [DeleteServiceLinkedRole](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/delete-service-linked-role.html) in *AWS CLI Command Reference*.
