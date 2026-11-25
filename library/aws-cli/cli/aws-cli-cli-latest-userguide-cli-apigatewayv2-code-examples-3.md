---
title: "API Gateway HTTP and WebSocket API examples using AWS CLI: create-integration"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_apigatewayv2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use API Gateway HTTP and WebSocket API examples using AWS CLI: create-integration."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-apigatewayv2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-apigatewayv2-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-apigatewayv2-code-examples-4.md
---

# API Gateway HTTP and WebSocket API examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_apigatewayv2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use API Gateway HTTP and WebSocket API examples using AWS CLI: create-integration.

## create-integration

<a name="apigatewayv2_CreateIntegration_cli_topic"></a>

The following code example shows how to use create-integration.

AWS CLI
Example 1: To create a WebSocket API integration
The following create-integration example creates a mock integration for a WebSocket API.

```
aws apigatewayv2 create-integration \
    --api-id {{aabbccddee}} \
    --passthrough-behavior {{WHEN_NO_MATCH}} \
    --timeout-in-millis {{29000}} \
    --connection-type {{INTERNET}} \
    --integration-type {{MOCK}}
```
Output:

```
{
    "ConnectionType": "INTERNET",
    "IntegrationId": "0abcdef",
    "IntegrationResponseSelectionExpression": "${integration.response.statuscode}",
    "IntegrationType": "MOCK",
    "PassthroughBehavior": "WHEN_NO_MATCH",
    "PayloadFormatVersion": "1.0",
    "TimeoutInMillis": 29000
}
```
For more information, see [Set up a WebSocket API integration request in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-websocket-api-integration-requests.html) in the *Amazon API Gateway Developer Guide*.
Example 2: To create an HTTP API integration
The following create-integration example creates an AWS Lambda integration for an HTTP API.

```
aws apigatewayv2 create-integration \
    --api-id {{a1b2c3d4}} \
    --integration-type {{AWS_PROXY}} \
    --integration-uri {{arn:aws:lambda:us-west-2:123456789012:function:my-function}} \
    --payload-format-version {{2.0}}
```
Output:

## create-integration (cont. 1)

```
{
    "ConnectionType": "INTERNET",
    "IntegrationId": "0abcdef",
    "IntegrationMethod": "POST",
    "IntegrationType": "AWS_PROXY",
    "IntegrationUri": "arn:aws:lambda:us-west-2:123456789012:function:my-function",
    "PayloadFormatVersion": "2.0",
    "TimeoutInMillis": 30000
}
```
For more information, see [Configuring integrations for HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-develop-integrations.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [CreateIntegration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigatewayv2/create-integration.html) in *AWS CLI Command Reference*.

## create-route

<a name="apigatewayv2_CreateRoute_cli_topic"></a>

The following code example shows how to use create-route.

AWS CLI
Example 1: To create a $default route for a WebSocket or HTTP API
The following create-route example creates a $default route for a WebSocket or HTTP API.

```
aws apigatewayv2 create-route \
    --api-id {{aabbccddee}} \
    --route-key '{{$default}}'
```
Output:

```
{
    "ApiKeyRequired": false,
    "AuthorizationType": "NONE",
    "RouteKey": "$default",
    "RouteId": "1122334"
}
```
For more information, see [Create routes for WebSocket APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/websocket-api-develop-routes.html) in the *Amazon API Gateway Developer Guide*.
Example 2: To create a route for an HTTP API
The following create-route example creates a route named signup that accepts POST requests.

```
aws apigatewayv2 create-route \
    --api-id {{aabbccddee}} \
    --route-key '{{POST /signup}}'
```
Output:

```
{
    "ApiKeyRequired": false,
    "AuthorizationType": "NONE",
    "RouteKey": "POST /signup",
    "RouteId": "1122334"
}
```
For more information, see [Create routes for HTTP APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-develop-routes.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [CreateRoute](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigatewayv2/create-route.html) in *AWS CLI Command Reference*.
