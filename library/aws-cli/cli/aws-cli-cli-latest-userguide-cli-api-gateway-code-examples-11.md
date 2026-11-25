---
title: "API Gateway examples using AWS CLI: delete-usage-plan"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use API Gateway examples using AWS CLI: delete-usage-plan."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-10.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-12.md
---

# API Gateway examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use API Gateway examples using AWS CLI: delete-usage-plan.

## delete-usage-plan

<a name="api-gateway_DeleteUsagePlan_cli_topic"></a>

The following code example shows how to use delete-usage-plan.

AWS CLI
To delete a Usage Plan
The following delete-usage-plan example deletes the specified usage plan.

```
aws apigateway delete-usage-plan \
    --usage-plan-id {{a1b2c3}}
```
This command produces no output.
For more information, see [Set up usage plans for REST APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-create-usage-plans.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [DeleteUsagePlan](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/delete-usage-plan.html) in *AWS CLI Command Reference*.

## flush-stage-authorizers-cache

<a name="api-gateway_FlushStageAuthorizersCache_cli_topic"></a>

The following code example shows how to use flush-stage-authorizers-cache.

AWS CLI
To flush all authorizer cache entries on a stage
The following flush-stage-authorizers-cache example flushes all authorizer cache entries on a stage.

```
aws apigateway flush-stage-authorizers-cache \
    --rest-api-id {{1234123412}} \
    --stage-name {{dev}}
```
This command produces no output.
For more information, see [Use API Gateway Lambda authorizers](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-use-lambda-authorizer.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [FlushStageAuthorizersCache](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/flush-stage-authorizers-cache.html) in *AWS CLI Command Reference*.

## flush-stage-cache

<a name="api-gateway_FlushStageCache_cli_topic"></a>

The following code example shows how to use flush-stage-cache.

AWS CLI
To flush the cache for an API's stage
The following flush-stage-cache example flushes the cache of a stage.

```
aws apigateway flush-stage-cache \
    --rest-api-id {{1234123412}} \
    --stage-name {{dev}}
```
This command produces no output.
For more information, see [Cache settings for REST APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-caching.html#flush-api-caching) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [FlushStageCache](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/flush-stage-cache.html) in *AWS CLI Command Reference*.

## generate-client-certificate

<a name="api-gateway_GenerateClientCertificate_cli_topic"></a>

The following code example shows how to use generate-client-certificate.

AWS CLI
To create a Client-Side SSL Certificate
The following generate-client-certificate example creates a client-side SSL certificate.

```
aws apigateway generate-client-certificate \
    --description '{{My First Client Certificate}}'
```
Output:

```
{
    "clientCertificateId": "a1b2c3",
    "description": "My First Client Certificate",
    "pemEncodedCertificate": "-----BEGIN CERTIFICATE-----\nMIIC6TCCAdGgAwIBAgIJAKbyiCf2f5J2MA0GCSqGSIb3DQEBCwUAMDQxCzAJBgNVEXAMPLE\n-----END CERTIFICATE-----\n",
    "createdDate": "2016-02-23T23:39:00+00:00",
    "expirationDate": "2017-02-23T23:39:00+00:00",
    "tags": {}
}
```
For more information, see [Use an API Gateway-generated certificate for backend authentication in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/getting-started-client-side-ssl-authentication.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [GenerateClientCertificate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/generate-client-certificate.html) in *AWS CLI Command Reference*.
