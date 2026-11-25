---
title: "API Gateway examples using AWS CLI: get-client-certificate"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use API Gateway examples using AWS CLI: get-client-certificate."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-13.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-15.md
---

# API Gateway examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use API Gateway examples using AWS CLI: get-client-certificate.

## get-client-certificate

<a name="api-gateway_GetClientCertificate_cli_topic"></a>

The following code example shows how to use get-client-certificate.

AWS CLI
To get a client certificate
The following get-client-certificate example gets the client certificate with the ID a1b2c3.

```
aws apigateway get-client-certificate \
    --client-certificate-id {{a1b2c3}}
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
+  For API details, see [GetClientCertificate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/get-client-certificate.html) in *AWS CLI Command Reference*.

## get-client-certificates

<a name="api-gateway_GetClientCertificates_cli_topic"></a>

The following code example shows how to use get-client-certificates.

AWS CLI
To get a list of client certificates
The following get-client-certificates example gets a list of client certificates.

```
aws apigateway get-client-certificates
```
Output:

```
{
    "items": [
        {
            "pemEncodedCertificate": "-----BEGIN CERTIFICATE----- <certificate content> -----END CERTIFICATE-----",
            "clientCertificateId": "a1b2c3",
            "expirationDate": 1483556561,
            "description": "My Client Certificate",
            "createdDate": 1452020561
        }
    ]
}
```
For more information, see [Use an API Gateway-generated certificate for backend authentication in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/getting-started-client-side-ssl-authentication.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [GetClientCertificates](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/get-client-certificates.html) in *AWS CLI Command Reference*.

## get-deployment

<a name="api-gateway_GetDeployment_cli_topic"></a>

The following code example shows how to use get-deployment.

AWS CLI
To get information about a deployment
The following get-deployment example gets information about the specified deployment of a REST API.

```
aws apigateway get-deployment \
    --rest-api-id {{1234123412}} \
    --deployment-id {{ztt4m2}}
```
Output:

```
{
    "description": "myDeployment",
    "id": "ztt4m2",
    "createdDate": 1455218022
}
```
For more information, see [Create a deployment for a REST API in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/set-up-deployments.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [GetDeployment](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/get-deployment.html) in *AWS CLI Command Reference*.

## get-deployments

<a name="api-gateway_GetDeployments_cli_topic"></a>

The following code example shows how to use get-deployments.

AWS CLI
To get a list of deployments for a REST API
The following get-deployments example gets a list of deployments for the specified REST API.

```
aws apigateway get-deployments \
    --rest-api-id {{1234123412}}
```
Output:

```
{
    "items": [
        {
            "createdDate": 1453797217,
            "id": "0a2b4c",
            "description": "Deployed my API for the first time"
        }
    ]
}
```
For more information, see [Create a deployment for a REST API in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/set-up-deployments.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [GetDeployments](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/get-deployments.html) in *AWS CLI Command Reference*.
