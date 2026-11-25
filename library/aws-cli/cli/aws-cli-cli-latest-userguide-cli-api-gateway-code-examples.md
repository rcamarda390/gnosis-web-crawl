---
title: "API Gateway examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use API Gateway examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-2.md
---

# API Gateway examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use API Gateway examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with API Gateway.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## create-api-key

<a name="api-gateway_CreateApiKey_cli_topic"></a>

The following code example shows how to use create-api-key.

AWS CLI
To create an API key that is enabled for an existing API and Stage
The following create-api-key example creates an API key that is enabled for an existing API and stage.

```
aws apigateway create-api-key \
    --name '{{Dev API Key}}' \
    --description '{{Used for development}}' \
    --enabled \
    --stage-keys restApiId='a1b2c3d4e5',stageName='dev'
```
Output:

```
{
    "id": "c2b7jkd5ge",
    "value": "a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6EXAMPLE",
    "name": "Dev API Key",
    "description": "Used for development",
    "enabled": true,
    "createdDate": "2022-07-18T10:11:18-07:00",
    "lastUpdatedDate": "2022-07-18T10:11:18-07:00",
    "stageKeys": [
        "a1b2c3d4e5/dev"
    ]
}
```
For more information, see [Set up API keys for REST APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-setup-api-keys.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [CreateApiKey](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/create-api-key.html) in *AWS CLI Command Reference*.

## create-authorizer

<a name="api-gateway_CreateAuthorizer_cli_topic"></a>

The following code example shows how to use create-authorizer.

AWS CLI
Example 1: To create a token-based API Gateway Custom Authorizer for the API
The following create-authorizer example creates a token-based authorizer.

```
aws apigateway create-authorizer \
    --rest-api-id {{1234123412}} \
    --name '{{First_Token_Custom_Authorizer}}' \
    --type {{TOKEN}} \
    --authorizer-uri '{{arn:aws:apigateway:us-west-2:lambda:path/2015-03-31/functions/arn:aws:lambda:us-west-2:123456789012:function:customAuthFunction/invocations}}' \
    --identity-source '{{method.request.header.Authorization}}' \
    --authorizer-result-ttl-in-seconds {{300}}
```
Output:

```
{
    "authType": "custom",
    "name": "First_Token_Custom_Authorizer",
    "authorizerUri": "arn:aws:apigateway:us-west-2:lambda:path/2015-03-31/functions/arn:aws:lambda:us-west-2:123456789012:function:customAuthFunction/invocations",
    "authorizerResultTtlInSeconds": 300,
    "identitySource": "method.request.header.Authorization",
    "type": "TOKEN",
    "id": "z40xj0"
}
```
For more information, see [Use API Gateway Lambda authorizers](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-use-lambda-authorizer.html) in the *Amazon API Gateway Developer Guide*.
Example 2: To create a Cognito User Pools based API Gateway Custom Authorizer for the API
The following create-authorizer example creates a Cognito User Pools based API Gateway Custom Authorizer.

```
aws apigateway create-authorizer \
    --rest-api-id {{1234123412}} \
    --name '{{First_Cognito_Custom_Authorizer}}' \
    --type {{COGNITO_USER_POOLS}} \
    --provider-arns '{{arn:aws:cognito-idp:us-west-2:123456789012:userpool/us-west-2_aWcZeQbuD}}' \
    --identity-source '{{method.request.header.Authorization}}'
```
Output:
