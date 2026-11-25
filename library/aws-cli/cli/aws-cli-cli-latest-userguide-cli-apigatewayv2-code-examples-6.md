---
title: "API Gateway HTTP and WebSocket API examples using AWS CLI: delete-deployment"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_apigatewayv2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use API Gateway HTTP and WebSocket API examples using AWS CLI: delete-deployment."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-apigatewayv2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-apigatewayv2-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-apigatewayv2-code-examples-7.md
---

# API Gateway HTTP and WebSocket API examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_apigatewayv2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use API Gateway HTTP and WebSocket API examples using AWS CLI: delete-deployment.

## delete-deployment

<a name="apigatewayv2_DeleteDeployment_cli_topic"></a>

The following code example shows how to use delete-deployment.

AWS CLI
To delete a deployment
The following delete-deployment example deletes a deployment of an API.

```
aws apigatewayv2 delete-deployment \
    --api-id {{a1b2c3d4}} \
    --deployment-id {{a1b2c3}}
```
This command produces no output.
For more information, see [API deployment](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-basic-concept.html#apigateway-definition-api-deployment) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [DeleteDeployment](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigatewayv2/delete-deployment.html) in *AWS CLI Command Reference*.

## delete-domain-name

<a name="apigatewayv2_DeleteDomainName_cli_topic"></a>

The following code example shows how to use delete-domain-name.

AWS CLI
To delete a custom domain name
The following delete-domain-name example deletes a custom domain name.

```
aws apigatewayv2 delete-domain-name \
    --domain-name {{api.example.com}}
```
This command produces no output.
For more information, see [Setting up a regional custom domain name in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-regional-api-custom-domain-create.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [DeleteDomainName](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigatewayv2/delete-domain-name.html) in *AWS CLI Command Reference*.

## delete-integration

<a name="apigatewayv2_DeleteIntegration_cli_topic"></a>

The following code example shows how to use delete-integration.

AWS CLI
To delete an integration
The following delete-integration example deletes an API integration.

```
aws apigatewayv2 delete-integration \
    --api-id {{a1b2c3d4}} \
    --integration-id {{a1b2c3}}
```
This command produces no output.
For more information, see [Configuring integrations for HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-develop-integrations.html) and [Setting up WebSocket API integrations](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-websocket-api-integrations.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [DeleteIntegration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigatewayv2/delete-integration.html) in *AWS CLI Command Reference*.

## delete-route-settings

<a name="apigatewayv2_DeleteRouteSettings_cli_topic"></a>

The following code example shows how to use delete-route-settings.

AWS CLI
To delete route settings
The following delete-route-settings example deletes the route settings for the specified route.

```
aws apigatewayv2 delete-route-settings \
    --api-id {{a1b2c3d4}} \
    --stage-name {{dev}} \
    --route-key '{{GET /pets}}'
```
This command produces no output.
For more information, see [Working with routes for HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-develop-routes.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [DeleteRouteSettings](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigatewayv2/delete-route-settings.html) in *AWS CLI Command Reference*.

## delete-route

<a name="apigatewayv2_DeleteRoute_cli_topic"></a>

The following code example shows how to use delete-route.

AWS CLI
To delete a route
The following delete-route example deletes an API route.

```
aws apigatewayv2 delete-route \
    --api-id {{a1b2c3d4}} \
    --route-id {{a1b2c3}}
```
This command produces no output.
For more information, see [Working with routes for HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-develop-routes.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [DeleteRoute](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigatewayv2/delete-route.html) in *AWS CLI Command Reference*.
