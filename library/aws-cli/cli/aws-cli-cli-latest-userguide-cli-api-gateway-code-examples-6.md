---
title: "API Gateway examples using AWS CLI: create-stage"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use API Gateway examples using AWS CLI: create-stage."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-7.md
---

# API Gateway examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use API Gateway examples using AWS CLI: create-stage.

## create-stage

<a name="api-gateway_CreateStage_cli_topic"></a>

The following code example shows how to use create-stage.

AWS CLI
Example 1: To create a stage in an API which will contain an existing deployment
The following create-stage example creates a stage named dev in an API, which contains an existing deployment.

```
aws apigateway create-stage \
    --rest-api-id {{1234123412}} \
    --stage-name '{{dev}}' \
    --description '{{Development stage}}' \
    --deployment-id {{a1b2c3}}
```
Output:

```
{
    "deploymentId": "a1b2c3",
    "stageName": "dev",
    "description": "Development stage",
    "cacheClusterEnabled": false,
    "cacheClusterStatus": "NOT_AVAILABLE",
    "methodSettings": {},
    "tracingEnabled": false,
    "createdDate": "2022-07-18T10:11:18-07:00",
    "lastUpdatedDate": "2022-07-18T10:11:18-07:00"
}
```
Example 2: To create a stage in an API which will contain an existing deployment and custom Stage Variables
The following create-stage example creates a stage named dev in an API, which contains an existing deployment and custom stage variables.

```
aws apigateway create-stage \
    --rest-api-id {{1234123412}} \
    --stage-name '{{dev}}' \
    --description '{{Development stage}}' \
    --deployment-id {{a1b2c3}} \
    --variables key='value',otherKey='otherValue'
```
Output:

## create-stage (cont. 1)

```
{
    "deploymentId": "a1b2c3",
    "stageName": "dev",
    "description": "Development stage",
    "cacheClusterEnabled": false,
    "cacheClusterStatus": "NOT_AVAILABLE",
    "methodSettings": {},
    "variables": {
        "key": "value",
        "otherKey": "otherValue"
    },
    "tracingEnabled": false,
    "createdDate": "2022-07-18T10:11:18-07:00",
    "lastUpdatedDate": "2022-07-18T10:11:18-07:00"
}
```
For more information, see [Set up a stage for a REST API in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/set-up-stages.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [CreateStage](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/create-stage.html) in *AWS CLI Command Reference*.

## create-usage-plan-key

<a name="api-gateway_CreateUsagePlanKey_cli_topic"></a>

The following code example shows how to use create-usage-plan-key.

AWS CLI
To associate an existing API key with a Usage Plan
The following create-usage-plan-key example associates an existing API key with a usage plan.

```
aws apigateway create-usage-plan-key \
    --usage-plan-id {{a1b2c3}} \
    --key-type {{"API_KEY"}} \
    --key-id {{4vq3yryqm5}}
```
Output:

```
{
    "id": "4vq3yryqm5",
    "type": "API_KEY",
    "value": "a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0",
    "name": "My API Key"
}
```
For more information, see [Set up usage plans for REST APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-create-usage-plans.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [CreateUsagePlanKey](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/create-usage-plan-key.html) in *AWS CLI Command Reference*.
