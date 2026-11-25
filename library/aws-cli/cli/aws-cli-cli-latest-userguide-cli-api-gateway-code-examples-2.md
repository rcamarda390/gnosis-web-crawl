---
title: "API Gateway examples using AWS CLI: create-authorizer (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use API Gateway examples using AWS CLI: create-authorizer (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-3.md
---

# API Gateway examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use API Gateway examples using AWS CLI: create-authorizer (cont. 1).

## create-authorizer (cont. 1)

```
{
    "authType": "cognito_user_pools",
    "identitySource": "method.request.header.Authorization",
    "name": "First_Cognito_Custom_Authorizer",
    "providerARNs": [
        "arn:aws:cognito-idp:us-west-2:123456789012:userpool/us-west-2_aWcZeQbuD"
    ],
    "type": "COGNITO_USER_POOLS",
    "id": "5yid1t"
}
```
For more information, see [Control access to REST APIs using Amazon Cognito user pools as an authorizer](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-integrate-with-cognito.html) in the *Amazon API Gateway Developer Guide*.
Example 3: To create a request-based API Gateway Custom Authorizer for the API
The following create-authorizer example creates a request-based authorizer.

```
aws apigateway create-authorizer \
    --rest-api-id {{1234123412}} \
    --name '{{First_Request_Custom_Authorizer}}' \
    --type {{REQUEST}} \
    --authorizer-uri '{{arn:aws:apigateway:us-west-2:lambda:path/2015-03-31/functions/arn:aws:lambda:us-west-2:123456789012:function:customAuthFunction/invocations}}' \
    --identity-source '{{method.request.header.Authorization,context.accountId}}' \
    --authorizer-result-ttl-in-seconds {{300}}
```
Output:

```
{
    "id": "z40xj0",
    "name": "First_Request_Custom_Authorizer",
    "type": "REQUEST",
    "authType": "custom",
    "authorizerUri": "arn:aws:apigateway:us-west-2:lambda:path/2015-03-31/functions/arn:aws:lambda:us-west-2:123456789012:function:customAuthFunction/invocations",
    "identitySource": "method.request.header.Authorization,context.accountId",
    "authorizerResultTtlInSeconds": 300
}
```
For more information, see [Use API Gateway Lambda authorizers](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-use-lambda-authorizer.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [CreateAuthorizer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/create-authorizer.html) in *AWS CLI Command Reference*.

## create-base-path-mapping

<a name="api-gateway_CreateBasePathMapping_cli_topic"></a>

The following code example shows how to use create-base-path-mapping.

AWS CLI
To create the base path mapping for a custom domain name
The following create-base-path-mapping example creates the base path mapping for a custom domain name.

```
aws apigateway create-base-path-mapping \
    --domain-name {{subdomain.domain.tld}} \
    --rest-api-id {{1234123412}} \
    --stage {{prod}} \
    --base-path {{v1}}
```
Output:

```
{
    "basePath": "v1",
    "restApiId": "1234123412",
    "stage": "prod"
}
```
For more information, see [Custom domain name for public REST APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/how-to-custom-domains.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [CreateBasePathMapping](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/create-base-path-mapping.html) in *AWS CLI Command Reference*.
