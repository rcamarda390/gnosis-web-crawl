---
title: "API Gateway HTTP and WebSocket API examples using AWS CLI: get-api-mapping"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_apigatewayv2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use API Gateway HTTP and WebSocket API examples using AWS CLI: get-api-mapping."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-apigatewayv2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-apigatewayv2-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-apigatewayv2-code-examples-9.md
---

# API Gateway HTTP and WebSocket API examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_apigatewayv2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use API Gateway HTTP and WebSocket API examples using AWS CLI: get-api-mapping.

## get-api-mapping

<a name="apigatewayv2_GetApiMapping_cli_topic"></a>

The following code example shows how to use get-api-mapping.

AWS CLI
To get information about an API mapping for a custom domain name
The following get-api-mapping example displays information about an API mapping for the api.example.com custom domain name.

```
aws apigatewayv2 get-api-mapping \
    --api-mapping-id {{a1b2c3}} \
    --domain-name {{api.example.com}}
```
Output:

```
{
    "ApiId": "a1b2c3d4",
    "ApiMappingId": "a1b2c3d5",
    "ApiMappingKey": "myTestApi",
    "Stage": "test"
}
```
For more information, see [Setting up a regional custom domain name in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-regional-api-custom-domain-create.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [GetApiMapping](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigatewayv2/get-api-mapping.html) in *AWS CLI Command Reference*.

## get-api-mappings

<a name="apigatewayv2_GetApiMappings_cli_topic"></a>

The following code example shows how to use get-api-mappings.

AWS CLI
To get API mappings for a custom domain name
The following get-api-mappings example displays a list of all of the API mappings for the api.example.com custom domain name.

```
aws apigatewayv2 get-api-mappings \
    --domain-name {{api.example.com}}
```
Output:

```
{
    "Items": [
        {
            "ApiId": "a1b2c3d4",
            "ApiMappingId": "a1b2c3d5",
            "ApiMappingKey": "myTestApi",
            "Stage": "test"
        },
        {
            "ApiId": "a5b6c7d8",
            "ApiMappingId": "a1b2c3d6",
            "ApiMappingKey": "myDevApi",
            "Stage": "dev"
        }
    ]
}
```
For more information, see [Setting up a regional custom domain name in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-regional-api-custom-domain-create.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [GetApiMappings](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigatewayv2/get-api-mappings.html) in *AWS CLI Command Reference*.

## get-api

<a name="apigatewayv2_GetApi_cli_topic"></a>

The following code example shows how to use get-api.

AWS CLI
To retrieve information about an API
The following get-api example displays information about an API.

```
aws apigatewayv2 get-api \
    --api-id {{a1b2c3d4}}
```
Output:

```
{
    "ApiEndpoint": "https://a1b2c3d4.execute-api.us-west-2.amazonaws.com",
    "ApiId": "a1b2c3d4",
    "ApiKeySelectionExpression": "$request.header.x-api-key",
    "CreatedDate": "2020-03-28T00:32:37Z",
    "Name": "my-api",
    "ProtocolType": "HTTP",
    "RouteSelectionExpression": "$request.method $request.path",
    "Tags": {
        "department": "finance"
    }
}
```
For more information, see [Develop HTTP APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-develop.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [GetApi](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigatewayv2/get-api.html) in *AWS CLI Command Reference*.
