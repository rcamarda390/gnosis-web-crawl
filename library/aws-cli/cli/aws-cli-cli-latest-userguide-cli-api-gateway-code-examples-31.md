---
title: "API Gateway examples using AWS CLI: update-api-key"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use API Gateway examples using AWS CLI: update-api-key."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-30.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-32.md
---

# API Gateway examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use API Gateway examples using AWS CLI: update-api-key.

## update-api-key

<a name="api-gateway_UpdateApiKey_cli_topic"></a>

The following code example shows how to use update-api-key.

AWS CLI
Example 1: To change the name for an API Key
The following update-api-key example changes the name for an API Key.

```
aws apigateway update-api-key \
    --api-key {{sNvjQDMReA1eEQPNAW8r37XsU2rDD7fc7m2SiMnu}} \
    --patch-operations op='replace',path='/name',value='newName'
```
Output:

```
{
    "description": "currentDescription",
    "enabled": true,
    "stageKeys": [
        "41t2j324r5/dev"
    ],
    "lastUpdatedDate": 1470086052,
    "createdDate": 1445460347,
    "id": "sNvjQDMReA1vEQPNzW8r3dXsU2rrD7fcjm2SiMnu",
    "name": "newName"
}
```
For more information, see [Set up API keys for REST APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-setup-api-keys.html) in the *Amazon API Gateway Developer Guide*.
Example 2: To disable the API Key
The following update-api-key example disables the API Key.

```
aws apigateway update-api-key \
    --api-key {{sNvjQDMReA1eEQPNAW8r37XsU2rDD7fc7m2SiMnu}} \
    --patch-operations op='replace',path='/enabled',value='false'
```
Output:

```
{
    "description": "currentDescription",
    "enabled": false,
    "stageKeys": [
        "41t2j324r5/dev"
    ],
    "lastUpdatedDate": 1470086052,
    "createdDate": 1445460347,
    "id": "sNvjQDMReA1vEQPNzW8r3dXsU2rrD7fcjm2SiMnu",
    "name": "newName"
}
```
For more information, see [Set up API keys for REST APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-setup-api-keys.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [UpdateApiKey](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/update-api-key.html) in *AWS CLI Command Reference*.

## update-authorizer

<a name="api-gateway_UpdateAuthorizer_cli_topic"></a>

The following code example shows how to use update-authorizer.

AWS CLI
Example 1: To change the name of the Custom Authorizer
The following update-authorizer example changes the name of the Custom Authorizer.

```
aws apigateway update-authorizer \
    --rest-api-id {{1234123412}} \
    --authorizer-id {{gfi4n3}} \
    --patch-operations op='replace',path='/name',value='testAuthorizer'
```
Output:

```
{
    "authType": "custom",
    "name": "testAuthorizer",
    "authorizerUri": "arn:aws:apigateway:us-west-2:lambda:path/2015-03-31/functions/arn:aws:lambda:us-west-2:123456789012:function:customAuthorizer/invocations",
    "authorizerResultTtlInSeconds": 300,
    "identitySource": "method.request.header.Authorization",
    "type": "TOKEN",
    "id": "gfi4n3"
}
```
For more information, see [Use API Gateway Lambda authorizers](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-use-lambda-authorizer.html) in the *Amazon API Gateway Developer Guide*.
Example 2: To change the Lambda Function that is invoked by the Custom Authorizer
The following update-authorizer example changes the Lambda Function that is invoked by the Custom Authorizer.

```
aws apigateway update-authorizer \
    --rest-api-id {{1234123412}} \
    --authorizer-id {{gfi4n3}} \
    --patch-operations op='replace',path='/authorizerUri',value='arn:aws:apigateway:us-west-2:lambda:path/2015-03-31/functions/arn:aws:lambda:us-west-2:123456789012:function:newAuthorizer/invocations'
```
Output:

## update-authorizer (cont. 1)

```
{
    "authType": "custom",
    "name": "testAuthorizer",
    "authorizerUri": "arn:aws:apigateway:us-west-2:lambda:path/2015-03-31/functions/arn:aws:lambda:us-west-2:123456789012:function:newAuthorizer/invocations",
    "authorizerResultTtlInSeconds": 300,
    "identitySource": "method.request.header.Authorization",
    "type": "TOKEN",
    "id": "gfi4n3"
}
```
For more information, see [Use API Gateway Lambda authorizers](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-use-lambda-authorizer.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [UpdateAuthorizer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/update-authorizer.html) in *AWS CLI Command Reference*.
