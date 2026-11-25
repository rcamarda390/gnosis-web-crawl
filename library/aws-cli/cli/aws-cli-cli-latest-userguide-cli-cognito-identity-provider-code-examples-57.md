---
title: "Amazon Cognito Identity Provider examples using AWS CLI: update-managed-login-branding (cont. 4)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Cognito Identity Provider examples using AWS CLI: update-managed-login-branding (cont. 4)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-56.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-58.md
---

# Amazon Cognito Identity Provider examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Cognito Identity Provider examples using AWS CLI: update-managed-login-branding (cont. 4).

## update-managed-login-branding (cont. 4)

For more information, see [Apply branding to managed login pages](https://docs.aws.amazon.com/cognito/latest/developerguide/managed-login-branding.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [UpdateManagedLoginBranding](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/update-managed-login-branding.html) in *AWS CLI Command Reference*.

## update-resource-server

<a name="cognito-identity-provider_UpdateResourceServer_cli_topic"></a>

The following code example shows how to use update-resource-server.

AWS CLI
To update a resource server
The following update-resource-server example updates the resource server Weather. It adds a new scope.

```
aws cognito-idp update-resource-server \
    --user-pool-id {{us-west-2_aaaaaaaaa}} \
    --identifier {{weather.example.com}} \
    --name {{Weather}} \
    --scopes ScopeName=NewScope,ScopeDescription="New scope description"
```
Output:

```
{
    "ResourceServer": {
        "UserPoolId": "us-west-2_aaaaaaaaa",
        "Identifier": "weather.example.com",
        "Name": "Happy",
        "Scopes": [
            {
                "ScopeName": "NewScope",
                "ScopeDescription": "New scope description"
            }
        ]
    }
}
```
For more information, see [Scopes, M2M, and resource servers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-define-resource-servers.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [UpdateResourceServer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/update-resource-server.html) in *AWS CLI Command Reference*.

## update-user-attributes

<a name="cognito-identity-provider_UpdateUserAttributes_cli_topic"></a>

The following code example shows how to use update-user-attributes.

AWS CLI
To update user attributes
The following update-user-attributes example updates the user attribute "nickname".

```
aws cognito-idp update-user-attributes \
    --access-token {{ACCESS_TOKEN}} \
    --user-attributes Name="nickname",Value="Dan"
```
Output:

```
{
    "CodeDeliveryDetailsList": []
}
```
For more information, see [Working with user attributes](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-attributes.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [UpdateUserAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/update-user-attributes.html) in *AWS CLI Command Reference*.

## update-user-pool-client

<a name="cognito-identity-provider_UpdateUserPoolClient_cli_topic"></a>

The following code example shows how to use update-user-pool-client.

AWS CLI
To update an app client
The following update-user-pool-client example updates the configuration of the requested app client.
