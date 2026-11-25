---
title: "API Gateway examples using AWS CLI: update-method-response"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use API Gateway examples using AWS CLI: update-method-response."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-34.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-36.md
---

# API Gateway examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use API Gateway examples using AWS CLI: update-method-response.

## update-method-response

<a name="api-gateway_UpdateMethodResponse_cli_topic"></a>

The following code example shows how to use update-method-response.

AWS CLI
Example 1: To create a new method response header for the 200 response in a method and define it as not required (default)
The following update-method-response example creates a new method response header for the 200 response in a method and defines it as not required (default).

```
aws apigateway update-method-response \
    --rest-api-id {{1234123412}} \
    --resource-id {{a1b2c3}} \
    --http-method {{GET}} \
    --status-code {{200}} \
    --patch-operations op="add",path="/responseParameters/method.response.header.custom-header",value="false"
```
Output:

```
{
    "statusCode": "200",
    "responseParameters": {
        "method.response.header.custom-header": false
    },
    "responseModels": {
        "application/json": "Empty"
    }
}
```
Example 2: To delete a response model for the 200 response in a method
The following update-method-response example deletes a response model for the 200 response in a method.

```
aws apigateway update-method-response \
    --rest-api-id {{1234123412}} \
    --resource-id {{a1b2c3}} \
    --http-method {{GET}} \
    --status-code {{200}} \
    --patch-operations op="remove",path="/responseModels/application~1json"
```
Output:

```
{
    "statusCode": "200"
}
```
For more information, see [Set up a method response in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-method-settings-method-response.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [UpdateMethodResponse](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/update-method-response.html) in *AWS CLI Command Reference*.

## update-method

<a name="api-gateway_UpdateMethod_cli_topic"></a>

The following code example shows how to use update-method.

AWS CLI
Example 1: To modify a method to require an API key
The following update-method example modifies the method to require an API key.

```
aws apigateway update-method \
    --rest-api-id {{1234123412}} \
    --resource-id {{a1b2c3}} \
    --http-method {{GET}} \
    --patch-operations op="replace",path="/apiKeyRequired",value="true"
```
Output:

```
{
    "httpMethod": "GET",
    "authorizationType": "NONE",
    "apiKeyRequired": true,
    "methodResponses": {
        "200": {
            "statusCode": "200",
            "responseModels": {}
        }
    },
    "methodIntegration": {
        "type": "AWS",
        "httpMethod": "POST",
        "uri": "arn:aws:apigateway:us-west-2:lambda:path/2015-03-31/functions/arn:aws:lambda:us-west-2:123456789111:function:hello-world/invocations",
        "passthroughBehavior": "WHEN_NO_MATCH",
        "contentHandling": "CONVERT_TO_TEXT",
        "timeoutInMillis": 29000,
        "cacheNamespace": "h7i8j9",
        "cacheKeyParameters": [],
        "integrationResponses": {
            "200": {
                "statusCode": "200",
                "responseTemplates": {}
            }
        }
    }
}
```
Example 2: To modify a method to require IAM authorization
The following update-method example modifies the method to require IAM authorization.

```
aws apigateway update-method \
    --rest-api-id {{1234123412}} \
    --resource-id {{a1b2c3}} \
    --http-method {{GET}} \
    --patch-operations op="replace",path="/authorizationType",value="AWS_IAM"
```
Output:
