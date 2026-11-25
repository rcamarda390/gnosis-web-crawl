---
title: "API Gateway examples using AWS CLI: put-method-response"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use API Gateway examples using AWS CLI: put-method-response."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-27.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-29.md
---

# API Gateway examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use API Gateway examples using AWS CLI: put-method-response.

## put-method-response

<a name="api-gateway_PutMethodResponse_cli_topic"></a>

The following code example shows how to use put-method-response.

AWS CLI
To create a method response under the specified status code with a custom method response header
The following put-method-response example creates a method response under the specified status code with a custom method response header.

```
aws apigateway put-method-response \
    --rest-api-id {{1234123412}} \
    --resource-id {{a1b2c3}} \
    --http-method {{GET}} \
    --status-code {{400}} \
    --response-parameters {{"method.response.header.custom-header=false"}}
```
Output:

```
{
    "statusCode": "400",
    "responseParameters": {
        "method.response.header.custom-header": false
    }
}
```
For more information, see [Set up a method response in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-method-settings-method-response.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [PutMethodResponse](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/put-method-response.html) in *AWS CLI Command Reference*.

## put-method

<a name="api-gateway_PutMethod_cli_topic"></a>

The following code example shows how to use put-method.

AWS CLI
To create a method for a resource in an API with no authorization, no API key, and a custom method request header
The following put-method example creates a method for a resource in an API with no authorization, no API key, and a custom method request header.

```
aws apigateway put-method \
    --rest-api-id {{1234123412}} \
    --resource-id {{a1b2c3}} \
    --http-method {{PUT}} \
    --authorization-type {{"NONE"}} \
    --no-api-key-required \
    --request-parameters {{"method.request.header.custom-header=false"}}
```
Output:

```
{
    "httpMethod": "PUT",
    "authorizationType": "NONE",
    "apiKeyRequired": false,
    "requestParameters": {
        "method.request.header.custom-header": false
    }
}
```
For more information, see [Set up a method request in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-method-settings-method-request.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [PutMethod](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/put-method.html) in *AWS CLI Command Reference*.

## put-rest-api

<a name="api-gateway_PutRestApi_cli_topic"></a>

The following code example shows how to use put-rest-api.

AWS CLI
Example 1: To overwrite an existing API using a Swagger template
The following put-rest-api example overwrites an existing API using a Swagger template.

```
aws apigateway put-rest-api \
    --rest-api-id {{1234123412}} \
    --mode {{overwrite}} \
    --body '{{fileb:///path/to/API_Swagger_template.json}}'
```
Output:

```
{
    "id": "1234123412",
    "name": "MyAPI",
    "description": "API defined by a Swagger template",
    "createdDate": "2016-02-23T23:39:00+00:00",
    "version": "1.0",
    "apiKeySource": "HEADER",
    "endpointConfiguration": {
        "types": [
            "EDGE"
        ]
    },
    "disableExecuteApiEndpoint": false,
    "rootResourceId": "a1b2c3d4f5"
}
```
For more information, see [Import an OpenAPI file to update an existing API definition](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-import-api-update.html) in the *Amazon API Gateway Developer Guide*.
Example 2: To merge a Swagger template into an existing API
The following put-rest-api example merges a Swagger template into an existing API.

```
aws apigateway put-rest-api \
    --rest-api-id {{1234123412}} \
    --mode {{merge}} \
    --body '{{fileb:///path/to/API_Swagger_template.json}}'
```
Output:
