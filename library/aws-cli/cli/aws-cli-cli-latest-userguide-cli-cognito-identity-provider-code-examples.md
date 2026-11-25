---
title: "Amazon Cognito Identity Provider examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Cognito Identity Provider examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-2.md
---

# Amazon Cognito Identity Provider examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Cognito Identity Provider examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Amazon Cognito Identity Provider.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## add-custom-attributes

<a name="cognito-identity-provider_AddCustomAttributes_cli_topic"></a>

The following code example shows how to use add-custom-attributes.

AWS CLI
To add a custom attribute
The following add-custom-attributes example adds a custom attribute CustomAttr1 to a user pool. It is a String type, and requires a minimum of 1 character and a maximum of 15. It is not required.

```
aws cognito-idp add-custom-attributes \
    --user-pool-id {{us-west-2_aaaaaaaaa}} \
    --custom-attributes Name="CustomAttr1",AttributeDataType="String",DeveloperOnlyAttribute=false,Required=false,StringAttributeConstraints="{MinLength=1,MaxLength=15}"
```
This command produces no output.
For more information, see [Working with user attributes](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-attributes.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [AddCustomAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/add-custom-attributes.html) in *AWS CLI Command Reference*.

## admin-add-user-to-group

<a name="cognito-identity-provider_AdminAddUserToGroup_cli_topic"></a>

The following code example shows how to use admin-add-user-to-group.

AWS CLI
To add a user to a group
The following admin-add-user-to-group example adds user Jane to group MyGroup.

```
aws cognito-idp admin-add-user-to-group \
    --user-pool-id {{us-west-2_aaaaaaaaa}} \
    --username {{Jane}} \
    --group-name {{MyGroup}}
```
This command produces no output.
For more information, see [Adding groups to a user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-user-groups.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [AdminAddUserToGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/admin-add-user-to-group.html) in *AWS CLI Command Reference*.

## admin-confirm-sign-up

<a name="cognito-identity-provider_AdminConfirmSignUp_cli_topic"></a>

The following code example shows how to use admin-confirm-sign-up.

AWS CLI
To confirm user registration
The following admin-confirm-sign-up example confirms user jane@example.com.

```
aws cognito-idp admin-confirm-sign-up \
    --user-pool-id {{us-west-2_aaaaaaaaa}} \
    --username {{jane@example.com}}
```
This command produces no output.
For more information, see [Signing up and confirming user accounts](https://docs.aws.amazon.com/cognito/latest/developerguide/signing-up-users-in-your-app.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [AdminConfirmSignUp](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/admin-confirm-sign-up.html) in *AWS CLI Command Reference*.
