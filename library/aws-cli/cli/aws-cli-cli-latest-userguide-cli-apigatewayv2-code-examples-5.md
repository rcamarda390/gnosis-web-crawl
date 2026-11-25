---
title: "API Gateway HTTP and WebSocket API examples using AWS CLI: delete-access-log-settings"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_apigatewayv2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use API Gateway HTTP and WebSocket API examples using AWS CLI: delete-access-log-settings."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-apigatewayv2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-apigatewayv2-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-apigatewayv2-code-examples-6.md
---

# API Gateway HTTP and WebSocket API examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_apigatewayv2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use API Gateway HTTP and WebSocket API examples using AWS CLI: delete-access-log-settings.

## delete-access-log-settings

<a name="apigatewayv2_DeleteAccessLogSettings_cli_topic"></a>

The following code example shows how to use delete-access-log-settings.

AWS CLI
To disable access logging for an API
The following delete-access-log-settings example deletes the access log settings for the $default stage of an API. To disable access logging for a stage, delete its access log settings.

```
aws apigatewayv2 delete-access-log-settings \
    --api-id {{a1b2c3d4}} \
    --stage-name '{{$default}}'
```
This command produces no output.
For more information, see [Configuring logging for an HTTP API](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-logging.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [DeleteAccessLogSettings](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigatewayv2/delete-access-log-settings.html) in *AWS CLI Command Reference*.

## delete-api-mapping

<a name="apigatewayv2_DeleteApiMapping_cli_topic"></a>

The following code example shows how to use delete-api-mapping.

AWS CLI
To delete an API mapping
The following delete-api-mapping example deletes an API mapping for the api.example.com custom domain name.

```
aws apigatewayv2 delete-api-mapping \
    --api-mapping-id {{a1b2c3}} \
    --domain-name {{api.example.com}}
```
This command produces no output.
For more information, see [Setting up a regional custom domain name in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-regional-api-custom-domain-create.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [DeleteApiMapping](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigatewayv2/delete-api-mapping.html) in *AWS CLI Command Reference*.

## delete-api

<a name="apigatewayv2_DeleteApi_cli_topic"></a>

The following code example shows how to use delete-api.

AWS CLI
To delete an API
The following delete-api example deletes an API.

```
aws apigatewayv2 delete-api \
    --api-id {{a1b2c3d4}}
```
This command produces no output.
For more information, see [Working with HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api.html) and [Working with WebSocket APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-websocket-api.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [DeleteApi](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigatewayv2/delete-api.html) in *AWS CLI Command Reference*.

## delete-authorizer

<a name="apigatewayv2_DeleteAuthorizer_cli_topic"></a>

The following code example shows how to use delete-authorizer.

AWS CLI
To delete an authorizer
The following delete-authorizer example deletes an authorizer.

```
aws apigatewayv2 delete-authorizer \
    --api-id {{a1b2c3d4}} \
    --authorizer-id {{a1b2c3}}
```
This command produces no output.
For more information, see [Controlling access to HTTP APIs with JWT authorizers](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-jwt-authorizer.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [DeleteAuthorizer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigatewayv2/delete-authorizer.html) in *AWS CLI Command Reference*.

## delete-cors-configuration

<a name="apigatewayv2_DeleteCorsConfiguration_cli_topic"></a>

The following code example shows how to use delete-cors-configuration.

AWS CLI
To delete the CORS configuration for an HTTP API
The following delete-cors-configuration example disables CORS for an HTTP API by deleting its CORS configuration.

```
aws apigatewayv2 delete-cors-configuration \
    --api-id {{a1b2c3d4}}
```
This command produces no output.
For more information, see [Configuring CORS for an HTTP API](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-cors.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [DeleteCorsConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigatewayv2/delete-cors-configuration.html) in *AWS CLI Command Reference*.
