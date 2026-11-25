---
title: "API Gateway examples using AWS CLI: update-integration"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use API Gateway examples using AWS CLI: update-integration."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-33.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-35.md
---

# API Gateway examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use API Gateway examples using AWS CLI: update-integration.

## update-integration

<a name="api-gateway_UpdateIntegration_cli_topic"></a>

The following code example shows how to use update-integration.

AWS CLI
Example 1: To add the 'Content-Type: application/json' Mapping Template configured with Input Passthrough
The following update-integration example adds the 'Content-Type: application/json' Mapping Template configured with Input Passthrough.

```
aws apigateway update-integration \
    --rest-api-id {{a1b2c3d4e5}} \
    --resource-id {{a1b2c3}} \
    --http-method {{POST}} \
    --patch-operations {{"op='add',path='/requestTemplates/application~1json'"}}
```
Output:

```
{
    "type": "MOCK",
    "requestTemplates": {
        "application/json": null
    },
    "passthroughBehavior": "WHEN_NO_MATCH",
    "timeoutInMillis": 29000,
    "cacheNamespace": "a1b2c3",
    "cacheKeyParameters": []
}
```
Example 2: To update (replace) the 'Content-Type: application/json' Mapping Template configured with a custom template
The following update-integration example updates (replaces) the 'Content-Type: application/json' Mapping Template configured with a custom template.

```
aws apigateway update-integration \
    --rest-api-id {{a1b2c3d4e5}} \
    --resource-id {{a1b2c3}} \
    --http-method {{POST}} \
    --patch-operations "op='replace',path='/requestTemplates/application~1json',value='{"example": "json"}'"
```
Output:

```
{
    "type": "MOCK",
    "requestTemplates": {
        "application/json": "{\"example\": \"json\"}"
    },
    "passthroughBehavior": "WHEN_NO_MATCH",
    "timeoutInMillis": 29000,
    "cacheNamespace": "a1b2c3",
    "cacheKeyParameters": []
}
```
Example 3: To update (replace) a custom template associated with 'Content-Type: application/json' with Input Passthrough
The following update-integration example updates (replaces) a custom template associated with 'Content-Type: application/json' with Input Passthrough.

## update-integration (cont. 1)

```
aws apigateway update-integration \
    --rest-api-id {{a1b2c3d4e5}} \
    --resource-id {{a1b2c3}} \
    --http-method {{POST}} \
    --patch-operations {{"op='replace',path='requestTemplates/application~1json'"}}
```
Output:

```
{
    "type": "MOCK",
    "requestTemplates": {
        "application/json": null
    },
    "passthroughBehavior": "WHEN_NO_MATCH",
    "timeoutInMillis": 29000,
    "cacheNamespace": "a1b2c3",
    "cacheKeyParameters": []
}
```
Example 4: To remove the 'Content-Type: application/json' Mapping Template
The following update-integration example removes the 'Content-Type: application/json' Mapping Template.

```
aws apigateway update-integration \
    --rest-api-id {{a1b2c3d4e5}} \
    --resource-id {{a1b2c3}} \
    --http-method {{POST}} \
    --patch-operations {{"op='remove',path='/requestTemplates/application~1json'"}}
```
Output:

```
{
    "type": "MOCK",
    "passthroughBehavior": "WHEN_NO_MATCH",
    "timeoutInMillis": 29000,
    "cacheNamespace": "a1b2c3",
    "cacheKeyParameters": []
}
```
For more information, see [Mapping template transformations for REST APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/models-mappings.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [UpdateIntegration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/update-integration.html) in *AWS CLI Command Reference*.
