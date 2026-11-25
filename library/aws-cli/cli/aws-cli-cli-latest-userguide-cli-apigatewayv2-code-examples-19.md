---
title: "API Gateway HTTP and WebSocket API examples using AWS CLI: update-deployment"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_apigatewayv2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use API Gateway HTTP and WebSocket API examples using AWS CLI: update-deployment."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-apigatewayv2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-apigatewayv2-code-examples-18.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-apigatewayv2-code-examples-20.md
---

# API Gateway HTTP and WebSocket API examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_apigatewayv2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use API Gateway HTTP and WebSocket API examples using AWS CLI: update-deployment.

## update-deployment

<a name="apigatewayv2_UpdateDeployment_cli_topic"></a>

The following code example shows how to use update-deployment.

AWS CLI
To change a deployment's description
The following update-deployment example updates a deployment's description.

```
aws apigatewayv2 update-deployment \
    --api-id {{a1b2c3d4}} \
    --deployment-id {{abcdef}} \
    --description '{{Manual deployment to fix integration test failures.}}'
```
Output:

```
{
    "AutoDeployed": false,
    "CreatedDate": "2020-02-05T16:21:48+00:00",
    "DeploymentId": "abcdef",
    "DeploymentStatus": "DEPLOYED",
    "Description": "Manual deployment to fix integration test failures."
}
```
For more information, see [Developing an HTTP API in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-develop.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [UpdateDeployment](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigatewayv2/update-deployment.html) in *AWS CLI Command Reference*.

## update-domain-name

<a name="apigatewayv2_UpdateDomainName_cli_topic"></a>

The following code example shows how to use update-domain-name.

AWS CLI
To update a custom domain name
The following update-domain-name example specifies a new ACM certificate for the api.example.com custom domain name.

```
aws apigatewayv2 update-domain-name \
    --domain-name {{api.example.com}} \
    --domain-name-configurations {{CertificateArn=arn:aws:acm:us-west-2:123456789012:certificate/123456789012-1234-1234-1234-12345678}}
```
Output:

```
{
    "ApiMappingSelectionExpression": "$request.basepath",
    "DomainName": "regional.example.com",
    "DomainNameConfigurations": [
        {
            "ApiGatewayDomainName": "d-id.execute-api.us-west-2.amazonaws.com",
            "CertificateArn": "arn:aws:acm:us-west-2:123456789012:certificate/123456789012-1234-1234-1234-12345678",
            "EndpointType": "REGIONAL",
            "HostedZoneId": "123456789111",
            "SecurityPolicy": "TLS_1_2",
            "DomainNameStatus": "AVAILABLE"
        }
    ]
}
```
For more information, see [Setting up a regional custom domain name in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-regional-api-custom-domain-create.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [UpdateDomainName](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigatewayv2/update-domain-name.html) in *AWS CLI Command Reference*.

## update-integration

<a name="apigatewayv2_UpdateIntegration_cli_topic"></a>

The following code example shows how to use update-integration.

AWS CLI
To update a Lambda integration
The following update-integration example updates an existing AWS Lambda integration to use the specified Lambda function.

```
aws apigatewayv2 update-integration \
    --api-id {{a1b2c3d4}} \
    --integration-id {{a1b2c3}} \
    --integration-uri {{arn:aws:apigateway:us-west-2:lambda:path/2015-03-31/functions/arn:aws:lambda:us-west-2:123456789012:function:my-new-function/invocations}}
```
Output:

```
{
    "ConnectionType": "INTERNET",
    "IntegrationId": "a1b2c3",
    "IntegrationMethod": "POST",
    "IntegrationType": "AWS_PROXY",
    "IntegrationUri": "arn:aws:apigateway:us-west-2:lambda:path/2015-03-31/functions/arn:aws:lambda:us-west-2:123456789012:function:my-new-function/invocations",
    "PayloadFormatVersion": "2.0",
    "TimeoutInMillis": 5000
}
```
For more information, see [Configuring integrations for HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-develop-integrations.html) and [Setting up WebSocket API integrations](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-websocket-api-integrations.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [UpdateIntegration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigatewayv2/update-integration.html) in *AWS CLI Command Reference*.
