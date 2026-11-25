---
title: "API Gateway examples using AWS CLI: delete-model"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use API Gateway examples using AWS CLI: delete-model."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-9.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-11.md
---

# API Gateway examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use API Gateway examples using AWS CLI: delete-model.

## delete-model

<a name="api-gateway_DeleteModel_cli_topic"></a>

The following code example shows how to use delete-model.

AWS CLI
To delete a model in the given API
The following delete-model example deletes a model in the given API.

```
aws apigateway delete-model \
    --rest-api-id {{1234123412}} \
    --model-name '{{customModel}}'
```
This command produces no output.
For more information, see [Data models for REST APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/models-mappings-models.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [DeleteModel](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/delete-model.html) in *AWS CLI Command Reference*.

## delete-resource

<a name="api-gateway_DeleteResource_cli_topic"></a>

The following code example shows how to use delete-resource.

AWS CLI
To delete a resource in an API
The following delete-resource example deletes a resource in an API.

```
aws apigateway delete-resource \
    --rest-api-id {{1234123412}} \
    --resource-id {{a1b2c3}}
```
This command produces no output.
For more information, see [Develop REST APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/rest-api-develop.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [DeleteResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/delete-resource.html) in *AWS CLI Command Reference*.

## delete-rest-api

<a name="api-gateway_DeleteRestApi_cli_topic"></a>

The following code example shows how to use delete-rest-api.

AWS CLI
To delete an API
The following delete-rest-api example deletes the specified API.

```
aws apigateway delete-rest-api \
    --rest-api-id {{1234123412}}
```
This command produces no output.
For more information, see [Develop REST APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/rest-api-develop.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [DeleteRestApi](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/delete-rest-api.html) in *AWS CLI Command Reference*.

## delete-stage

<a name="api-gateway_DeleteStage_cli_topic"></a>

The following code example shows how to use delete-stage.

AWS CLI
To delete a stage in an API
The following delete-stage example deletes a stage in an API.

```
aws apigateway delete-stage \
    --rest-api-id {{1234123412}} \
    --stage-name '{{dev}}'
```
This command produces no output.
For more information, see [Set up a stage for a REST API in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/set-up-stages.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [DeleteStage](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/delete-stage.html) in *AWS CLI Command Reference*.

## delete-usage-plan-key

<a name="api-gateway_DeleteUsagePlanKey_cli_topic"></a>

The following code example shows how to use delete-usage-plan-key.

AWS CLI
To remove an API key from a Usage Plan
The following delete-usage-plan-key example removes an API key from a usage plan.

```
aws apigateway delete-usage-plan-key \
    --usage-plan-id {{a1b2c3}} \
    --key-id {{1NbjQzMReAkeEQPNAW8r3dXsU2rDD7fc7f2Sipnu}}
```
This command produces no output.
For more information, see [Set up usage plans for REST APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-create-usage-plans.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [DeleteUsagePlanKey](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/delete-usage-plan-key.html) in *AWS CLI Command Reference*.
