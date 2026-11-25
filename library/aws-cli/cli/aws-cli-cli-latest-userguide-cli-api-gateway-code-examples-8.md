---
title: "API Gateway examples using AWS CLI: delete-client-certificate"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use API Gateway examples using AWS CLI: delete-client-certificate."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-9.md
---

# API Gateway examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use API Gateway examples using AWS CLI: delete-client-certificate.

## delete-client-certificate

<a name="api-gateway_DeleteClientCertificate_cli_topic"></a>

The following code example shows how to use delete-client-certificate.

AWS CLI
To delete a client certificate
The following delete-client-certificate example deletes the specified client certificate.

```
aws apigateway delete-client-certificate \
    --client-certificate-id {{a1b2c3}}
```
This command produces no output.
For more information, see [Use an API Gateway-generated certificate for backend authentication in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/getting-started-client-side-ssl-authentication.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [DeleteClientCertificate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/delete-client-certificate.html) in *AWS CLI Command Reference*.

## delete-deployment

<a name="api-gateway_DeleteDeployment_cli_topic"></a>

The following code example shows how to use delete-deployment.

AWS CLI
To delete a deployment in an API
The following delete-deployment example deletes a deployment in an API.

```
aws apigateway delete-deployment \
    --rest-api-id {{1234123412}} \
    --deployment-id {{a1b2c3}}
```
This command produces no output.
For more information, see [Deploy REST APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/how-to-deploy-api.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [DeleteDeployment](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/delete-deployment.html) in *AWS CLI Command Reference*.

## delete-domain-name-access-association

<a name="api-gateway_DeleteDomainNameAccessAssociation_cli_topic"></a>

The following code example shows how to use delete-domain-name-access-association.

AWS CLI
To delete a domain name access association
The following delete-domain-name-access-association example deletes a domain name access association between a private custom domain name and VPC endpoint.

```
aws apigateway delete-domain-name-access-association \
    --domain-name-access-association-arn {{arn:aws:apigateway:us-west-2:123456789012:/domainnameaccessassociations/domainname/my.private.domain.tld/vpcesource/vpce-abcd1234efg}}
```
This command produces no output.
For more information, see [Custom domain names for private APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-private-custom-domains.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [DeleteDomainNameAccessAssociation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/delete-domain-name-access-association.html) in *AWS CLI Command Reference*.

## delete-domain-name

<a name="api-gateway_DeleteDomainName_cli_topic"></a>

The following code example shows how to use delete-domain-name.

AWS CLI
To delete a custom domain name
The following delete-domain-name example deletes a custom domain name.

```
aws apigateway delete-domain-name \
    --domain-name '{{api.domain.tld}}'
```
This command produces no output.
For more information, see [Custom domain name for public REST APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/how-to-custom-domains.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [DeleteDomainName](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/delete-domain-name.html) in *AWS CLI Command Reference*.
