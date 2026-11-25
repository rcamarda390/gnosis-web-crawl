---
title: "Amazon Cognito Identity Provider examples using AWS CLI: confirm-forgot-password"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Cognito Identity Provider examples using AWS CLI: confirm-forgot-password."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-10.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-12.md
---

# Amazon Cognito Identity Provider examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Cognito Identity Provider examples using AWS CLI: confirm-forgot-password.

## confirm-forgot-password

<a name="cognito-identity-provider_ConfirmForgotPassword_cli_topic"></a>

The following code example shows how to use confirm-forgot-password.

AWS CLI
To confirm a forgotten password
The following confirm-forgot-password example confirms a forgotten password for username diego@example.com.

```
aws cognito-idp confirm-forgot-password \
    --client-id {{3n4b5urk1ft4fl3mg5e62d9ado}} \
    --username {{diego@example.com}} \
    --password {{PASSWORD}} \
    --confirmation-code {{CONF_CODE}}
```
This command produces no output.
For more information, see [Passwords, account recovery, and password policies](https://docs.aws.amazon.com/cognito/latest/developerguide/managing-users-passwords.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [ConfirmForgotPassword](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/confirm-forgot-password.html) in *AWS CLI Command Reference*.

## confirm-sign-up

<a name="cognito-identity-provider_ConfirmSignUp_cli_topic"></a>

The following code example shows how to use confirm-sign-up.

AWS CLI
To confirm sign-up
The following confirm-sign-up example confirms sign-up for username diego@example.com.

```
aws cognito-idp confirm-sign-up \
    --client-id {{3n4b5urk1ft4fl3mg5e62d9ado}} \
    --username {{diego@example.com}} \
    --confirmation-code {{CONF_CODE}}
```
Output:

```
{
    "Session": "AYABeEXAMPLEhLPy6WfPnN0bJ3VYeUg7Ryh2mB1xOCy2CFvpZx5jSEXAMPLE"
}
```
For more information, see [Signing up and confirming user accounts](https://docs.aws.amazon.com/cognito/latest/developerguide/signing-up-users-in-your-app.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [ConfirmSignUp](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/confirm-sign-up.html) in *AWS CLI Command Reference*.

## create-group

<a name="cognito-identity-provider_CreateGroup_cli_topic"></a>

The following code example shows how to use create-group.

AWS CLI
Example 1: To create a group
The following create-group example creates a group with a description.

```
aws cognito-idp create-group \
    --user-pool-id {{us-west-2_aaaaaaaaa}} \
    --group-name {{MyNewGroup}} \
    --description {{"New group."}}
```
Output:

```
{
    "Group": {
        "GroupName": "MyNewGroup",
        "UserPoolId": "us-west-2_aaaaaaaaa",
        "Description": "New group.",
        "LastModifiedDate": 1548270073.795,
        "CreationDate": 1548270073.795
    }
}
```
For more information, see [Adding groups to a user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-user-groups.html) in the *Amazon Cognito Developer Guide*.
Example 2: To create a group with a role and precedence
The following create-group example creates a group with a description. It also includes a role and precedence.

```
aws cognito-idp create-group \
    --user-pool-id {{us-west-2_aaaaaaaaa}} \
    --group-name {{MyNewGroupWithRole}} \
    --description {{"New group with a role."}} \
    --role-arn {{arn:aws:iam::123456789012:role/MyNewGroupRole}} \
    --precedence {{2}}
```
Output:

```
{
    "Group": {
        "GroupName": "MyNewGroupWithRole",
        "UserPoolId": "us-west-2_aaaaaaaaa",
        "Description": "New group with a role.",
        "RoleArn": "arn:aws:iam::123456789012:role/MyNewGroupRole",
        "Precedence": 2,
        "LastModifiedDate": 1548270211.761,
        "CreationDate": 1548270211.761
    }
}
```
For more information, see [Adding groups to a user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-user-groups.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [CreateGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/create-group.html) in *AWS CLI Command Reference*.
