---
title: "AWS IoT Greengrass examples using AWS CLI: delete-subscription-definition"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_greengrass_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT Greengrass examples using AWS CLI: delete-subscription-definition."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-greengrass-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-greengrass-code-examples-17.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-greengrass-code-examples-19.md
---

# AWS IoT Greengrass examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_greengrass_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT Greengrass examples using AWS CLI: delete-subscription-definition.

## delete-subscription-definition

<a name="greengrass_DeleteSubscriptionDefinition_cli_topic"></a>

The following code example shows how to use delete-subscription-definition.

AWS CLI
To delete a subscription definition
The following delete-subscription-definition example deletes the specified Greengrass subscription definition. If you delete a subscription that is being used by a group, that group can't be deployed successfully.

```
aws greengrass delete-subscription-definition \
    --subscription-definition-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
This command produces no output.
For more information, see [Configure subscriptions](https://docs.aws.amazon.com/greengrass/v1/developerguide/config_subs.html) in the *AWS IoT Greengrass Developer Guide*.
+  For API details, see [DeleteSubscriptionDefinition](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/greengrass/delete-subscription-definition.html) in *AWS CLI Command Reference*.

## disassociate-role-from-group

<a name="greengrass_DisassociateRoleFromGroup_cli_topic"></a>

The following code example shows how to use disassociate-role-from-group.

AWS CLI
To disassociate the role from a Greengrass group
The following disassociate-role-from-group example disassociates the IAM role from the specified Greengrass group.

```
aws greengrass disassociate-role-from-group \
    --group-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "DisassociatedAt": "2019-09-10T20:05:49Z"
}
```
For more information, see [Configure the group role](https://docs.aws.amazon.com/greengrass/v1/developerguide/config-iam-roles.html) in the *AWS IoT Greengrass Developer Guide*.
+  For API details, see [DisassociateRoleFromGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/greengrass/disassociate-role-from-group.html) in *AWS CLI Command Reference*.

## disassociate-service-role-from-account

<a name="greengrass_DisassociateServiceRoleFromAccount_cli_topic"></a>

The following code example shows how to use disassociate-service-role-from-account.

AWS CLI
To disassociate a service role from your AWS account
The following disassociate-service-role-from-account example removes the service role that is associated with your AWS account. If you are not using the service role in any AWS Region, use the delete-role-policy command to detach the AWSGreengrassResourceAccessRolePolicy managed policy from the role, and then use the delete-role command to delete the role.

```
aws greengrass disassociate-service-role-from-account
```
Output:

```
{
    "DisassociatedAt": "2019-06-25T22:12:55Z"
}
```
For more information, see [Greengrass service role](https://docs.aws.amazon.com/greengrass/v1/developerguide/service-role.html) in the *AWS IoT Greengrass Developer Guide*.
+  For API details, see [DisassociateServiceRoleFromAccount](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/greengrass/disassociate-service-role-from-account.html) in *AWS CLI Command Reference*.

## get-associated-role

<a name="greengrass_GetAssociatedRole_cli_topic"></a>

The following code example shows how to use get-associated-role.

AWS CLI
To get the role associated with a Greengrass group
The following get-associated-role example gets the IAM role that's associated with the specified Greengrass group. The group role is used by local Lambda functions and connectors to access AWS services.

```
aws greengrass get-associated-role \
    --group-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "RoleArn": "arn:aws:iam::123456789012:role/GG-Group-Role",
    "AssociatedAt": "2019-09-10T20:03:30Z"
}
```
For more information, see [Configure the group role](https://docs.aws.amazon.com/greengrass/v1/developerguide/config-iam-roles.html) in the *AWS IoT Greengrass Developer Guide*.
+  For API details, see [GetAssociatedRole](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/greengrass/get-associated-role.html) in *AWS CLI Command Reference*.
