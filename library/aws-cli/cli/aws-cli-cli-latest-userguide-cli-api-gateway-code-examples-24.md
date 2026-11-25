---
title: "API Gateway examples using AWS CLI: get-usage-plan-key"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use API Gateway examples using AWS CLI: get-usage-plan-key."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-23.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-25.md
---

# API Gateway examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use API Gateway examples using AWS CLI: get-usage-plan-key.

## get-usage-plan-key

<a name="api-gateway_GetUsagePlanKey_cli_topic"></a>

The following code example shows how to use get-usage-plan-key.

AWS CLI
To get the details of an API key associated with a Usage Plan
The following get-usage-plan-key example gets the details of an API key associated with the specified usage plan.

```
aws apigateway get-usage-plan-key \
    --usage-plan-id {{a1b2c3}} \
    --key-id {{1NbjQzMReAkeEQPNAW8r3dXsU2rDD7fc7f2Sipnu}}
```
Output:

```
{
    "id": "1NbjQzMReAkeEQPNAW8r3dXsU2rDD7fc7f2Sipnu",
    "type": "API_KEY",
    "name": "MyApiKey"
}
```
For more information, see [Set up usage plans for REST APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-create-usage-plans.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [GetUsagePlanKey](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/get-usage-plan-key.html) in *AWS CLI Command Reference*.

## get-usage-plan-keys

<a name="api-gateway_GetUsagePlanKeys_cli_topic"></a>

The following code example shows how to use get-usage-plan-keys.

AWS CLI
To get the list of API keys associated with a Usage Plan
The following get-usage-plan-keys example gets the list of API keys associated with the specified usage plan.

```
aws apigateway get-usage-plan-keys \
    --usage-plan-id {{a1b2c3}}
```
Output:

```
{
    "items": [
        {
            "id": "1NbjQzMReAkeEQPNAW8r3dXsU2rDD7fc7f2Sipnu",
            "type": "API_KEY",
            "name": "MyApiKey"
        }
    ]
}
```
For more information, see [Set up usage plans for REST APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-create-usage-plans.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [GetUsagePlanKeys](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/get-usage-plan-keys.html) in *AWS CLI Command Reference*.

## get-usage-plan

<a name="api-gateway_GetUsagePlan_cli_topic"></a>

The following code example shows how to use get-usage-plan.

AWS CLI
To get the details of a Usage Plan
The following get-usage-plan example gets the details of the specified usage plan.

```
aws apigateway get-usage-plan \
    --usage-plan-id {{a1b2c3}}
```
Output:

```
{
    "id": "a1b2c3",
    "name": "MyUsagePlan",
    "description": "My usage plan",
    "apiStages": [
        {
            "apiId": "1234123412",
            "stage": "dev"
        }
    ],
    "throttle": {
        "burstLimit": 100,
        "rateLimit": 50.0
    },
    "quota": {
        "limit": 5000,
        "offset": 0,
        "period": "MONTH"
    }
}
```
For more information, see [Set up usage plans for REST APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-create-usage-plans.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [GetUsagePlan](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/get-usage-plan.html) in *AWS CLI Command Reference*.
