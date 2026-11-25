---
title: "API Gateway examples using AWS CLI: delete-integration-response"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use API Gateway examples using AWS CLI: delete-integration-response."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-10.md
---

# API Gateway examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use API Gateway examples using AWS CLI: delete-integration-response.

## delete-integration-response

<a name="api-gateway_DeleteIntegrationResponse_cli_topic"></a>

The following code example shows how to use delete-integration-response.

AWS CLI
To delete an integration response for a given resource, method, and status code in an API
The following delete-integration-response example deletes an integration response for a given resource, method, and status code in an API.

```
aws apigateway delete-integration-response \
    --rest-api-id {{1234123412}} \
    --resource-id {{a1b2c3}} \
    --http-method {{GET}} \
    --status-code {{200}}
```
This command produces no output.
For more information, see [Set up an integration response in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-integration-settings-integration-response.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [DeleteIntegrationResponse](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/delete-integration-response.html) in *AWS CLI Command Reference*.

## delete-integration

<a name="api-gateway_DeleteIntegration_cli_topic"></a>

The following code example shows how to use delete-integration.

AWS CLI
To delete an integration for a given resource and method in an API
The following delete-integration example deletes an integration for a given resource and method in an API.

```
aws apigateway delete-integration \
    --rest-api-id {{1234123412}} \
    --resource-id {{a1b2c3}} \
    --http-method {{GET}}
```
This command produces no output.
For more information, see [Integrations for REST APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/how-to-integration-settings.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [DeleteIntegration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/delete-integration.html) in *AWS CLI Command Reference*.

## delete-method-response

<a name="api-gateway_DeleteMethodResponse_cli_topic"></a>

The following code example shows how to use delete-method-response.

AWS CLI
To delete a method response for the given resource, method, and status code in an API
The following delete-method-response example deletes a method response for the given resource, method, and status code in an API.

```
aws apigateway delete-method-response \
    --rest-api-id {{1234123412}} \
    --resource-id {{a1b2c3}} \
    --http-method {{GET}} \
    --status-code {{200}}
```
This command produces no output.
For more information, see [Set up a method response in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-method-settings-method-response.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [DeleteMethodResponse](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/delete-method-response.html) in *AWS CLI Command Reference*.

## delete-method

<a name="api-gateway_DeleteMethod_cli_topic"></a>

The following code example shows how to use delete-method.

AWS CLI
To delete a method for the given resource in an API
The following delete-method example deletes a method for the given resource in an API.

```
aws apigateway delete-method \
    --rest-api-id {{1234123412}} \
    --resource-id {{a1b2c3}} \
    --http-method {{GET}}
```
This command produces no output.
For more information, see [Methods for REST APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/how-to-method-settings.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [DeleteMethod](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/delete-method.html) in *AWS CLI Command Reference*.
