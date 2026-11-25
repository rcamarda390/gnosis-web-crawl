---
title: "Amazon Cognito Identity Provider examples using AWS CLI: admin-create-user"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Cognito Identity Provider examples using AWS CLI: admin-create-user."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-3.md
---

# Amazon Cognito Identity Provider examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Cognito Identity Provider examples using AWS CLI: admin-create-user.

## admin-create-user

<a name="cognito-identity-provider_AdminCreateUser_cli_topic"></a>

The following code example shows how to use admin-create-user.

AWS CLI
To create a user
The following admin-create-user example creates a user with the specified settings email address and phone number.

```
aws cognito-idp admin-create-user \
    --user-pool-id {{us-west-2_aaaaaaaaa}} \
    --username {{diego}} \
    --user-attributes {{Name=email,Value=diego@example.com}} Name=phone_number,Value="+15555551212" \
    --message-action {{SUPPRESS}}
```
Output:

```
{
    "User": {
        "Username": "diego",
        "Attributes": [
            {
                "Name": "sub",
                "Value": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
            },
            {
                "Name": "phone_number",
                "Value": "+15555551212"
            },
            {
                "Name": "email",
                "Value": "diego@example.com"
            }
        ],
        "UserCreateDate": 1548099495.428,
        "UserLastModifiedDate": 1548099495.428,
        "Enabled": true,
        "UserStatus": "FORCE_CHANGE_PASSWORD"
    }
}
```
For more information, see [Creating user accounts as administrator](https://docs.aws.amazon.com/cognito/latest/developerguide/how-to-create-user-accounts.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [AdminCreateUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/admin-create-user.html) in *AWS CLI Command Reference*.

## admin-delete-user-attributes

<a name="cognito-identity-provider_AdminDeleteUserAttributes_cli_topic"></a>

The following code example shows how to use admin-delete-user-attributes.

AWS CLI
To delete a user attribute
The following admin-delete-user-attributes example deletes a custom attribute CustomAttr1 for user diego@example.com.

```
aws cognito-idp admin-delete-user-attributes \
    --user-pool-id {{us-west-2_aaaaaaaaa}} \
    --username {{diego@example.com}} \
    --user-attribute-names {{"custom:CustomAttr1"}}
```
This command produces no output.
For more information, see [Working with user attributes](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-attributes.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [AdminDeleteUserAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/admin-delete-user-attributes.html) in *AWS CLI Command Reference*.

## admin-delete-user

<a name="cognito-identity-provider_AdminDeleteUser_cli_topic"></a>

The following code example shows how to use admin-delete-user.

AWS CLI
To delete a user
The following admin-delete-user example deletes a user.

```
aws cognito-idp admin-delete-user \
    --user-pool-id {{us-west-2_aaaaaaaaa}} \
    --username {{diego@example.com}}
```
This command produces no output.
For more information, see [Managing and searching for user accounts](https://docs.aws.amazon.com/cognito/latest/developerguide/how-to-manage-user-accounts.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [AdminDeleteUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/admin-delete-user.html) in *AWS CLI Command Reference*.
