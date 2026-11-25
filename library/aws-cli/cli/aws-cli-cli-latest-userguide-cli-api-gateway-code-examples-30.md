---
title: "API Gateway examples using AWS CLI: test-invoke-method"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use API Gateway examples using AWS CLI: test-invoke-method."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-29.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-31.md
---

# API Gateway examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use API Gateway examples using AWS CLI: test-invoke-method.

## test-invoke-method

<a name="api-gateway_TestInvokeMethod_cli_topic"></a>

The following code example shows how to use test-invoke-method.

AWS CLI
Example 1: To test invoke the root resource in an API by making a GET request
The following test-invoke-method example tests an invocation of the root resource in an API by making a GET request.

```
aws apigateway test-invoke-method \
    --rest-api-id {{1234123412}} \
    --resource-id {{avl5sg8fw8}} \
    --http-method {{GET}} \
    --path-with-query-string '{{/}}'
```
Output:

```
{
    "status": 200,
    "body": "{\"message\": \"Welcome to the root resource\"}",
    "headers": {
        "Content-Type": "application/json"
    },
    "multiValueHeaders": {
        "Content-Type": [
            "application/json"
        ]
    },
    "log": "Execution log for request a1b2c3d4-5678-90ab-cdef-EXAMPLE11111\nWed Feb 24 00:51:47 UTC 2016 : Starting execution for request: a1b2c3d4-5678-90ab-cdef-EXAMPLE11111\nWed Feb 24 00:51:47 UTC 2016 : HTTP Method: GET, Resource Path: /\nWed Feb 24 00:51:47 UTC 2016 : Method completed with status: 200\n",
    "latency": 45
}
```
For more information, see [Use the API Gateway console to test a REST API method](https://docs.aws.amazon.com/apigateway/latest/developerguide/how-to-test-method.html) in the *Amazon API Gateway Developer Guide*.
Example 2: To test invoke a sub-resource in an API by making a GET request with a path parameter value specified
The following test-invoke-method example tests an invocation of a sub-resource in an API by making a GET request with a path parameter value specified.

```
aws apigateway test-invoke-method \
    --rest-api-id {{1234123412}} \
    --resource-id {{3gapai}} \
    --http-method {{GET}} \
    --path-with-query-string '{{/pets/1}}'
```
Output:

## test-invoke-method (cont. 1)

```
{
    "status": 200,
    "body": "{\"id\": 1, \"type\": \"dog\", \"price\": 249.99}",
    "headers": {
        "Content-Type": "application/json"
    },
    "multiValueHeaders": {
        "Content-Type": [
            "application/json"
        ]
    },
    "log": "Execution log for request a1b2c3d4-5678-90ab-cdef-EXAMPLE22222\nWed Feb 24 00:51:47 UTC 2016 : Starting execution for request: a1b2c3d4-5678-90ab-cdef-EXAMPLE22222\nWed Feb 24 00:51:47 UTC 2016 : HTTP Method: GET, Resource Path: /pets/1\nWed Feb 24 00:51:47 UTC 2016 : Method completed with status: 200\n",
    "latency": 52
}
```
For more information, see [Use the API Gateway console to test a REST API method](https://docs.aws.amazon.com/apigateway/latest/developerguide/how-to-test-method.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [TestInvokeMethod](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/test-invoke-method.html) in *AWS CLI Command Reference*.

## update-account

<a name="api-gateway_UpdateAccount_cli_topic"></a>

The following code example shows how to use update-account.

AWS CLI
To change the IAM Role ARN for logging to CloudWatch Logs
The following update-account example changes the IAM Role ARN for logging to CloudWatch Logs.

```
aws apigateway update-account \
    --patch-operations op='replace',path='/cloudwatchRoleArn',value='arn:aws:iam::123456789012:role/APIGatewayToCloudWatchLogs'
```
Output:

```
{
    "cloudwatchRoleArn": "arn:aws:iam::123456789012:role/APIGatewayToCloudWatchLogs",
    "throttleSettings": {
        "rateLimit": 1000.0,
        "burstLimit": 2000
    }
}
```
For more information, see [Set up CloudWatch logging for REST APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/set-up-logging.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [UpdateAccount](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/update-account.html) in *AWS CLI Command Reference*.
