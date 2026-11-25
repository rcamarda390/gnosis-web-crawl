---
title: "Amazon Cognito Identity Provider examples using AWS CLI: create-user-pool (cont. 4)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Cognito Identity Provider examples using AWS CLI: create-user-pool (cont. 4)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-19.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-21.md
---

# Amazon Cognito Identity Provider examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Cognito Identity Provider examples using AWS CLI: create-user-pool (cont. 4).

## create-user-pool (cont. 4)

For more information, see [Authenticating users with Amazon Cognito user pools](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [CreateUserPool](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/create-user-pool.html) in *AWS CLI Command Reference*.

## delete-group

<a name="cognito-identity-provider_DeleteGroup_cli_topic"></a>

The following code example shows how to use delete-group.

AWS CLI
To delete a group
The following delete-group example deletes a group.

```
aws cognito-idp delete-group \
    --user-pool-id {{us-west-2_aaaaaaaaa}} \
    --group-name {{MyGroupName}}
```
This command produces no output.
For more information, see [Adding groups to a user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-user-groups.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [DeleteGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/delete-group.html) in *AWS CLI Command Reference*.

## delete-identity-provider

<a name="cognito-identity-provider_DeleteIdentityProvider_cli_topic"></a>

The following code example shows how to use delete-identity-provider.

AWS CLI
To delete an identity provider
The following delete-identity-provider example deletes an identity provider.

```
aws cognito-idp delete-identity-provider \
    --user-pool-id {{us-west-2_aaaaaaaaa}} \
    --provider-name {{Facebook}}
```
This command produces no output.
For more information, see [User pool sign-in with third party identity providers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-identity-federation.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [DeleteIdentityProvider](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/delete-identity-provider.html) in *AWS CLI Command Reference*.

## delete-resource-server

<a name="cognito-identity-provider_DeleteResourceServer_cli_topic"></a>

The following code example shows how to use delete-resource-server.

AWS CLI
To delete a resource server
The following delete-resource-server example deletes a resource server named weather.example.com.

```
aws cognito-idp delete-resource-server \
    --user-pool-id {{us-west-2_aaaaaaaaa}} \
    --identifier {{weather.example.com}}
```
This command produces no output.
For more information, see [Scopes, M2M, and resource servers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-define-resource-servers.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [DeleteResourceServer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/delete-resource-server.html) in *AWS CLI Command Reference*.

## delete-user-attributes

<a name="cognito-identity-provider_DeleteUserAttributes_cli_topic"></a>

The following code example shows how to use delete-user-attributes.

AWS CLI
To delete a user attribute
The following delete-user-attributes example deletes the custom attribute "custom:attribute" from the currently signed-in user.

```
aws cognito-idp delete-user-attributes \
    --access-token {{ACCESS_TOKEN}} \
    --user-attribute-names {{"custom:department"}}
```
This command produces no output.
For more information, see [Working with user attributes](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-attributes.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [DeleteUserAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/delete-user-attributes.html) in *AWS CLI Command Reference*.
