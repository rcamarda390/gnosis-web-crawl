---
title: "Amazon Cognito Identity Provider examples using AWS CLI: describe-identity-provider"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Cognito Identity Provider examples using AWS CLI: describe-identity-provider."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-21.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-23.md
---

# Amazon Cognito Identity Provider examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Cognito Identity Provider examples using AWS CLI: describe-identity-provider.

## describe-identity-provider

<a name="cognito-identity-provider_DescribeIdentityProvider_cli_topic"></a>

The following code example shows how to use describe-identity-provider.

AWS CLI
To describe an identity provider
The following describe-identity-provider example describes an identity provider named Facebook.

```
aws cognito-idp describe-identity-provider \
    --user-pool-id {{us-west-2_aaaaaaaaa}} \
    --provider-name {{Facebook}}
```
Output:

```
{
    "IdentityProvider": {
        "UserPoolId": "us-west-2_aaaaaaaaa",
        "ProviderName": "Facebook",
        "ProviderType": "Facebook",
        "ProviderDetails": {
            "attributes_url": "https://graph.facebook.com/me?fields=",
            "attributes_url_add_attributes": "true",
        "authorize_scopes": "myscope",
            "authorize_url": "https://www.facebook.com/v2.9/dialog/oauth",
            "client_id": "11111",
            "client_secret": "11111",
            "token_request_method": "GET",
            "token_url": "https://graph.facebook.com/v2.9/oauth/access_token"
        },
        "AttributeMapping": {
            "username": "id"
        },
        "IdpIdentifiers": [],
        "LastModifiedDate": 1548105901.736,
        "CreationDate": 1548105901.736
    }
}
```
For more information, see [User pool sign-in with third party identity providers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-identity-federation.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [DescribeIdentityProvider](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/describe-identity-provider.html) in *AWS CLI Command Reference*.

## describe-resource-server

<a name="cognito-identity-provider_DescribeResourceServer_cli_topic"></a>

The following code example shows how to use describe-resource-server.

AWS CLI
To describe a resource server
The following describe-resource-server example describes the resource server weather.example.com.

```
aws cognito-idp describe-resource-server \
    --user-pool-id {{us-west-2_aaaaaaaaa}} \
    --identifier {{weather.example.com}}
```
Output:

```
{
    "ResourceServer": {
        "UserPoolId": "us-west-2_aaaaaaaaa",
        "Identifier": "weather.example.com",
        "Name": "Weather",
        "Scopes": [
            {
                "ScopeName": "weather.update",
                "ScopeDescription": "Update weather forecast"
            },
            {
                "ScopeName": "weather.read",
                "ScopeDescription": "Read weather forecasts"
            },
            {
                "ScopeName": "weather.delete",
                "ScopeDescription": "Delete a weather forecast"
            }
        ]
    }
}
```
For more information, see [Scopes, M2M, and resource servers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-define-resource-servers.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [DescribeResourceServer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/describe-resource-server.html) in *AWS CLI Command Reference*.

## describe-risk-configuration

<a name="cognito-identity-provider_DescribeRiskConfiguration_cli_topic"></a>

The following code example shows how to use describe-risk-configuration.

AWS CLI
To describe a risk configuration
The following describe-risk-configuration example describes the risk configuration associated with pool us-west-2\_aaaaaaaaa.

```
aws cognito-idp describe-risk-configuration \
    --user-pool-id {{us-west-2_aaaaaaaaa}}
```
Output:
