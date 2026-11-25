---
title: "API Gateway examples using AWS CLI: get-integration"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use API Gateway examples using AWS CLI: get-integration."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-18.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-20.md
---

# API Gateway examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use API Gateway examples using AWS CLI: get-integration.

## get-integration

<a name="api-gateway_GetIntegration_cli_topic"></a>

The following code example shows how to use get-integration.

AWS CLI
To get the integration configuration for a HTTP method defined under a REST API's resource
The following get-integration example gets the integration configuration for the GET method defined under a REST API's resource.

```
aws apigateway get-integration \
    --rest-api-id {{1234123412}} \
    --resource-id {{y9h6rt}} \
    --http-method {{GET}}
```
Output:

```
{
    "httpMethod": "POST",
    "integrationResponses": {
        "200": {
            "responseTemplates": {
                "application/json": null
            },
            "statusCode": "200"
        }
    },
    "cacheKeyParameters": [],
    "type": "AWS",
    "uri": "arn:aws:apigateway:us-west-2:lambda:path/2015-03-31/functions/arn:aws:lambda:us-west-2:123456789012:function:My_Function/invocations",
    "cacheNamespace": "y9h6rt"
}
```
For more information, see [Integrations for REST APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/how-to-integration-settings.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [GetIntegration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/get-integration.html) in *AWS CLI Command Reference*.

## get-method-response

<a name="api-gateway_GetMethodResponse_cli_topic"></a>

The following code example shows how to use get-method-response.

AWS CLI
To get the method response resource configuration for a HTTP method defined under a REST API's resource
The following get-method-response example gets the method response resource configuration for the 200 status code of the GET method defined under a REST API's resource.

```
aws apigateway get-method-response \
    --rest-api-id {{1234123412}} \
    --resource-id {{y9h6rt}} \
    --http-method {{GET}} \
    --status-code {{200}}
```
Output:

```
{
    "responseModels": {
        "application/json": "Empty"
    },
    "statusCode": "200"
}
```
For more information, see [Set up a method response in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-method-settings-method-response.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [GetMethodResponse](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/get-method-response.html) in *AWS CLI Command Reference*.

## get-method

<a name="api-gateway_GetMethod_cli_topic"></a>

The following code example shows how to use get-method.

AWS CLI
To get the method resource configuration for a HTTP method defined under a REST API's resource
The following get-method example gets the method resource configuration for the GET method defined under a REST API's resource.

```
aws apigateway get-method \
    --rest-api-id {{1234123412}} \
    --resource-id {{y9h6rt}} \
    --http-method {{GET}}
```
Output:

```
{
    "apiKeyRequired": false,
    "httpMethod": "GET",
    "methodIntegration": {
        "integrationResponses": {
            "200": {
                "responseTemplates": {
                    "application/json": null
                },
                "statusCode": "200"
            }
        },
        "cacheKeyParameters": [],
        "uri": "arn:aws:apigateway:us-west-2:lambda:path/2015-03-31/functions/arn:aws:lambda:us-west-2:123456789012:function:My_Function/invocations",
        "httpMethod": "POST",
        "cacheNamespace": "y9h6rt",
        "type": "AWS"
    },
    "requestParameters": {},
    "methodResponses": {
        "200": {
            "responseModels": {
                "application/json": "Empty"
            },
            "statusCode": "200"
        }
    },
    "authorizationType": "NONE"
}
```
For more information, see [Methods for REST APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/how-to-method-settings.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [GetMethod](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/get-method.html) in *AWS CLI Command Reference*.
