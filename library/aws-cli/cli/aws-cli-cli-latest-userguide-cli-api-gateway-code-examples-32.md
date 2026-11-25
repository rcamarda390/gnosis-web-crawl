---
title: "API Gateway examples using AWS CLI: update-base-path-mapping"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use API Gateway examples using AWS CLI: update-base-path-mapping."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-31.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-33.md
---

# API Gateway examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use API Gateway examples using AWS CLI: update-base-path-mapping.

## update-base-path-mapping

<a name="api-gateway_UpdateBasePathMapping_cli_topic"></a>

The following code example shows how to use update-base-path-mapping.

AWS CLI
To change the base path for a custom domain name
The following update-base-path-mapping example changes the base path for a custom domain name.

```
aws apigateway update-base-path-mapping \
    --domain-name {{api.domain.tld}} \
    --base-path {{prod}} \
    --patch-operations op='replace',path='/basePath',value='v1'
```
Output:

```
{
    "basePath": "v1",
    "restApiId": "1234123412",
    "stage": "api"
}
```
For more information, see [Use API mappings to connect API stages to a custom domain name for REST APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/rest-api-mappings.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [UpdateBasePathMapping](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/update-base-path-mapping.html) in *AWS CLI Command Reference*.

## update-client-certificate

<a name="api-gateway_UpdateClientCertificate_cli_topic"></a>

The following code example shows how to use update-client-certificate.

AWS CLI
To update the description of a client certificate
The following update-client-certificate example updates the description of a client certificate.

```
aws apigateway update-client-certificate \
    --client-certificate-id {{a1b2c3}} \
    --patch-operations op='replace',path='/description',value='My new description'
```
Output:

```
{
    "clientCertificateId": "a1b2c3",
    "description": "My new description",
    "pemEncodedCertificate": "-----BEGIN CERTIFICATE-----\nMIIC6TCCAdGgAwIBAgIJAKbyiCf2f5J2MA0GCSqGSIb3DQEBCwUAMDQxCzAJBgNVEXAMPLE\n-----END CERTIFICATE-----\n",
    "createdDate": "2016-02-23T23:39:00+00:00",
    "expirationDate": "2017-02-23T23:39:00+00:00",
    "tags": {}
}
```
For more information, see [Use an API Gateway-generated certificate for backend authentication in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/getting-started-client-side-ssl-authentication.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [UpdateClientCertificate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/update-client-certificate.html) in *AWS CLI Command Reference*.

## update-deployment

<a name="api-gateway_UpdateDeployment_cli_topic"></a>

The following code example shows how to use update-deployment.

AWS CLI
To change the description of a deployment
The following update-deployment example changes the description of a deployment.

```
aws apigateway update-deployment \
    --rest-api-id {{1234123412}} \
    --deployment-id {{ztt4m2}} \
    --patch-operations op='replace',path='/description',value='newDescription'
```
Output:

```
{
    "description": "newDescription",
    "id": "ztt4m2",
    "createdDate": 1455218022
}
```
For more information, see [Deploy REST APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/how-to-deploy-api.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [UpdateDeployment](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/update-deployment.html) in *AWS CLI Command Reference*.
