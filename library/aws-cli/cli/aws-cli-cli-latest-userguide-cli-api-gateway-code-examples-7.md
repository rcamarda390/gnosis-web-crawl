---
title: "API Gateway examples using AWS CLI: create-usage-plan"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use API Gateway examples using AWS CLI: create-usage-plan."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-8.md
---

# API Gateway examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use API Gateway examples using AWS CLI: create-usage-plan.

## create-usage-plan

<a name="api-gateway_CreateUsagePlan_cli_topic"></a>

The following code example shows how to use create-usage-plan.

AWS CLI
To create a usage plan with throttle and quota limits that resets at the beginning of the month
The following create-usage-plan example creates a usage plan with throttle and quota limits that resets at the beginning of the month.

```
aws apigateway create-usage-plan \
    --name {{"New Usage Plan"}} \
    --description {{"A new usage plan"}} \
    --throttle {{burstLimit=10,rateLimit=5}} \
    --quota {{limit=500,offset=0,period=MONTH}}
```
Output:

```
{
    "id": "a1b2c3",
    "name": "New Usage Plan",
    "description": "A new usage plan",
    "apiStages": [],
    "throttle": {
        "burstLimit": 10,
        "rateLimit": 5.0
    },
    "quota": {
        "limit": 500,
        "offset": 0,
        "period": "MONTH"
    }
}
```
For more information, see [Set up usage plans for REST APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-create-usage-plans.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [CreateUsagePlan](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/create-usage-plan.html) in *AWS CLI Command Reference*.

## delete-api-key

<a name="api-gateway_DeleteApiKey_cli_topic"></a>

The following code example shows how to use delete-api-key.

AWS CLI
To delete an API key
The following delete-api-key example deletes the specified API key.

```
aws apigateway delete-api-key \
    --api-key {{8bklk8bl1k3sB38D9B3l0enyWT8c09B30lkq0blk}}
```
This command produces no output.
For more information, see [Set up API keys for REST APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-setup-api-keys.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [DeleteApiKey](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/delete-api-key.html) in *AWS CLI Command Reference*.

## delete-authorizer

<a name="api-gateway_DeleteAuthorizer_cli_topic"></a>

The following code example shows how to use delete-authorizer.

AWS CLI
To delete a Custom Authorizer in an API
The following delete-authorizer example deletes a custom authorizer in an API.

```
aws apigateway delete-authorizer \
    --rest-api-id {{1234123412}} \
    --authorizer-id {{7gkfbo}}
```
This command produces no output.
For more information, see [Use API Gateway Lambda authorizers](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-use-lambda-authorizer.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [DeleteAuthorizer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/delete-authorizer.html) in *AWS CLI Command Reference*.

## delete-base-path-mapping

<a name="api-gateway_DeleteBasePathMapping_cli_topic"></a>

The following code example shows how to use delete-base-path-mapping.

AWS CLI
To delete a base path mapping for a custom domain name
The following delete-base-path-mapping example deletes a base path mapping for a custom domain name.

```
aws apigateway delete-base-path-mapping \
    --domain-name '{{api.domain.tld}}' \
    --base-path '{{dev}}'
```
This command produces no output.
For more information, see [Use API mappings to connect API stages to a custom domain name for REST APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/rest-api-mappings.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [DeleteBasePathMapping](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/delete-base-path-mapping.html) in *AWS CLI Command Reference*.
