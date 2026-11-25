---
title: "API Gateway examples using AWS CLI: update-model"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use API Gateway examples using AWS CLI: update-model."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-36.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-38.md
---

# API Gateway examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use API Gateway examples using AWS CLI: update-model.

## update-model

<a name="api-gateway_UpdateModel_cli_topic"></a>

The following code example shows how to use update-model.

AWS CLI
Example 1: To change the description of a model in an API
The following update-model example changes the description of a model in an API.

```
aws apigateway update-model \
    --rest-api-id {{1234123412}} \
    --model-name '{{Empty}}' \
    --patch-operations op=replace,path=/description,value='New Description'
```
Output:

```
{
    "id": "a1b2c3",
    "name": "Empty",
    "description": "New Description",
    "schema": "{\n  \"$schema\": \"http://json-schema.org/draft-04/schema#\",\n  \"title\" : \"Empty Schema\",\n  \"type\" : \"object\"\n}",
    "contentType": "application/json"
}
```
Example 2: To change the schema of a model in an API
The following update-model example changes the schema of a model in an API.

```
aws apigateway update-model \
    --rest-api-id {{1234123412}} \
    --model-name '{{Empty}}' \
    --patch-operations op=replace,path=/schema,value='"{ \"$schema\": \"http://json-schema.org/draft-04/schema#\", \"title\" : \"Empty Schema\", \"type\" : \"object\" }"'
```
Output:

```
{
    "id": "a1b2c3",
    "name": "Empty",
    "description": "This is a default empty schema model",
    "schema": "{ \"$schema\": \"http://json-schema.org/draft-04/schema#\", \"title\" : \"Empty Schema\", \"type\" : \"object\" }",
    "contentType": "application/json"
}
```
For more information, see [Data models for REST APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/models-mappings-models.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [UpdateModel](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/update-model.html) in *AWS CLI Command Reference*.

## update-resource

<a name="api-gateway_UpdateResource_cli_topic"></a>

The following code example shows how to use update-resource.

AWS CLI
Example 1: To move a resource and place it under a different parent resource in an API
The following update-resource example moves a resource and places it under a different parent resource in an API.

```
aws apigateway update-resource \
    --rest-api-id {{1234123412}} \
    --resource-id {{1a2b3c}} \
    --patch-operations op=replace,path=/parentId,value='3c2b1a'
```
Output:

```
{
    "path": "/resource",
    "pathPart": "resource",
    "id": "1a2b3c",
    "parentId": "3c2b1a"
}
```
Example 2: To rename a resource (pathPart) in an API
The following update-resource example renames a resource (pathPart) in an API.

```
aws apigateway update-resource \
    --rest-api-id {{1234123412}} \
    --resource-id {{1a2b3c}} \
    --patch-operations {{op=replace,path=/pathPart,value=newresourcename}}
```
Output:

```
{
    "path": "/newresourcename",
    "pathPart": "newresourcename",
    "id": "1a2b3c",
    "parentId": "3c2b1a"
}
```
For more information, see [Develop REST APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/rest-api-develop.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [UpdateResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/update-resource.html) in *AWS CLI Command Reference*.
