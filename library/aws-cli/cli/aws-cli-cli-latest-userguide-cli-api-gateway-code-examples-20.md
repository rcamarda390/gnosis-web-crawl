---
title: "API Gateway examples using AWS CLI: get-model-template"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use API Gateway examples using AWS CLI: get-model-template."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-19.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-21.md
---

# API Gateway examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use API Gateway examples using AWS CLI: get-model-template.

## get-model-template

<a name="api-gateway_GetModelTemplate_cli_topic"></a>

The following code example shows how to use get-model-template.

AWS CLI
To get the mapping template for a model defined under a REST API
The following get-model-template example gets the mapping template for the Empty model defined under a REST API.

```
aws apigateway get-model-template \
    --rest-api-id {{1234123412}} \
    --model-name {{Empty}}
```
Output:

```
{
    "value": "#set($inputRoot = $input.path('$'))\n{ }"
}
```
For more information, see [Mapping template transformations for REST APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/models-mappings.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [GetModelTemplate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/get-model-template.html) in *AWS CLI Command Reference*.

## get-model

<a name="api-gateway_GetModel_cli_topic"></a>

The following code example shows how to use get-model.

AWS CLI
To get the configuration for a model defined under a REST API
The following get-model example gets the configuration for the Empty model defined under a REST API.

```
aws apigateway get-model \
    --rest-api-id {{1234123412}} \
    --model-name {{Empty}}
```
Output:

```
{
    "contentType": "application/json",
    "description": "This is a default empty schema model",
    "name": "Empty",
    "id": "etd5w5",
    "schema": "{\n  \"$schema\": \"http://json-schema.org/draft-04/schema#\",\n  \"title\" : \"Empty Schema\",\n  \"type\" : \"object\"\n}"
}
```
For more information, see [Data models for REST APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/models-mappings-models.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [GetModel](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/get-model.html) in *AWS CLI Command Reference*.

## get-models

<a name="api-gateway_GetModels_cli_topic"></a>

The following code example shows how to use get-models.

AWS CLI
To get a list of models for a REST API
The following get-models example gets a list of models for the specified REST API.

```
aws apigateway get-models \
    --rest-api-id {{1234123412}}
```
Output:

```
{
    "items": [
        {
            "description": "This is a default error schema model",
            "schema": "{\n  \"$schema\" : \"http://json-schema.org/draft-04/schema#\",\n  \"title\" : \"Error Schema\",\n  \"type\" : \"object\",\n  \"properties\" : {\n    \"message\" : { \"type\" : \"string\" }\n  }\n}",
            "contentType": "application/json",
            "id": "7tpbze",
            "name": "Error"
        },
        {
            "description": "This is a default empty schema model",
            "schema": "{\n  \"$schema\": \"http://json-schema.org/draft-04/schema#\",\n  \"title\" : \"Empty Schema\",\n  \"type\" : \"object\"\n}",
            "contentType": "application/json",
            "id": "etd5w5",
            "name": "Empty"
        }
    ]
}
```
For more information, see [Data models for REST APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/models-mappings-models.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [GetModels](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/get-models.html) in *AWS CLI Command Reference*.
