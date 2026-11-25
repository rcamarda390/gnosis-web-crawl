---
title: "API Gateway examples using AWS CLI: create-model"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use API Gateway examples using AWS CLI: create-model."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-6.md
---

# API Gateway examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use API Gateway examples using AWS CLI: create-model.

## create-model

<a name="api-gateway_CreateModel_cli_topic"></a>

The following code example shows how to use create-model.

AWS CLI
To create a model for an API
The following create-model example creates a model named firstModel for the specified API.

```
aws apigateway create-model \
    --rest-api-id {{1234123412}} \
    --name '{{firstModel}}' \
    --description '{{The First Model}}' \
    --content-type '{{application/json}}' \
    --schema '{{{ "$schema": "http://json-schema.org/draft-04/schema#", "title": "firstModel", "type": "object", "properties": { "firstProperty" : { "type": "object", "properties": { "key": { "type": "string" } } } } }}}'
```
Output:

```
{
    "contentType": "application/json",
    "description": "The First Model",
    "name": "firstModel",
    "id": "2rzg0l",
    "schema": "{ \"$schema\": \"http://json-schema.org/draft-04/schema#\", \"title\": \"firstModel\", \"type\": \"object\", \"properties\": { \"firstProperty\" : { \"type\": \"object\", \"properties\": { \"key\": { \"type\": \"string\" } } } } }"
}
```
For more information, see [Data models for REST APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/models-mappings-models.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [CreateModel](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/create-model.html) in *AWS CLI Command Reference*.

## create-resource

<a name="api-gateway_CreateResource_cli_topic"></a>

The following code example shows how to use create-resource.

AWS CLI
To create a resource in an API
The following create-resource example creates a resource with the path part new-resource under the specified parent resource in an API.

```
aws apigateway create-resource \
    --rest-api-id {{1234123412}} \
    --parent-id {{a1b2c3}} \
    --path-part '{{new-resource}}'
```
Output:

```
{
    "id": "b2c3d4",
    "parentId": "a1b2c3",
    "pathPart": "new-resource",
    "path": "/new-resource"
}
```
For more information, see [Develop REST APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/rest-api-develop.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [CreateResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/create-resource.html) in *AWS CLI Command Reference*.

## create-rest-api

<a name="api-gateway_CreateRestApi_cli_topic"></a>

The following code example shows how to use create-rest-api.

AWS CLI
Example 1: To create an API
The following create-rest-api example creates an API named My First API.

```
aws apigateway create-rest-api \
    --name '{{My First API}}' \
    --description '{{This is my first API}}'
```
Output:

```
{
    "id": "1234123412",
    "name": "My First API",
    "description": "This is my first API",
    "createdDate": "2022-07-18T10:11:18-07:00",
    "apiKeySource": "HEADER",
    "endpointConfiguration": {
        "types": [
            "EDGE"
        ]
    },
    "disableExecuteApiEndpoint": false,
    "rootResourceId": "a1b2c3d4e5"
}
```
Example 2: To create a duplicate API from an existing API
The following create-rest-api example creates a duplicate of an existing API by cloning it.

```
aws apigateway create-rest-api \
    --name '{{Copy of My First API}}' \
    --description '{{This is a copy of my first API}}' \
    --clone-from {{1234123412}}
```
Output:

```
{
    "id": "5678567856",
    "name": "Copy of My First API",
    "description": "This is a copy of my first API",
    "createdDate": "2022-07-18T10:19:04-07:00",
    "apiKeySource": "HEADER",
    "endpointConfiguration": {
        "types": [
            "EDGE"
        ]
    },
    "disableExecuteApiEndpoint": false,
    "rootResourceId": "f6g7h8i9j0"
}
```
For more information, see [Develop REST APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/rest-api-develop.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [CreateRestApi](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/create-rest-api.html) in *AWS CLI Command Reference*.
