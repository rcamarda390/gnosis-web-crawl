---
title: "API Gateway examples using AWS CLI: create-deployment"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use API Gateway examples using AWS CLI: create-deployment."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-4.md
---

# API Gateway examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use API Gateway examples using AWS CLI: create-deployment.

## create-deployment

<a name="api-gateway_CreateDeployment_cli_topic"></a>

The following code example shows how to use create-deployment.

AWS CLI
Example 1: To deploy the configured resources for an API to a new Stage
The following create-deployment example deploys the configured resources for an API to a new stage.

```
aws apigateway create-deployment \
    --rest-api-id {{1234123412}} \
    --stage-name {{dev}} \
    --stage-description '{{Development Stage}}' \
    --description '{{First deployment to the dev stage}}'
```
Output:

```
{
    "id": "ztt4m2",
    "description": "First deployment to the dev stage",
    "createdDate": "2022-07-18T10:11:18-07:00"
}
```
Example 2: To deploy the configured resources for an API to an existing stage
The following create-deployment example deploys the configured resources for an API to an existing stage.

```
aws apigateway create-deployment \
    --rest-api-id {{1234123412}} \
    --stage-name {{dev}} \
    --description '{{Second deployment to the dev stage}}'
```
Output:

```
{
    "id": "u3v4x5",
    "description": "Second deployment to the dev stage",
    "createdDate": "2022-07-18T10:19:04-07:00"
}
```
Example 3: To deploy the configured resources for an API to an existing stage with Stage Variables
The following create-deployment example deploys the configured resources for an API to an existing stage with stage variables.

```
aws apigateway create-deployment \
    --rest-api-id {{1234123412}} \
    --stage-name {{dev}} \
    --description '{{Third deployment to the dev stage}}' \
    --variables key='value',otherKey='otherValue'
```
Output:

## create-deployment (cont. 1)

```
{
    "id": "w5x6y7",
    "description": "Third deployment to the dev stage",
    "createdDate": "2022-07-18T10:25:42-07:00"
}
```
For more information, see [Deploy REST APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/how-to-deploy-api.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [CreateDeployment](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/create-deployment.html) in *AWS CLI Command Reference*.

## create-domain-name-access-association

<a name="api-gateway_CreateDomainNameAccessAssociation_cli_topic"></a>

The following code example shows how to use create-domain-name-access-association.

AWS CLI
To create a domain name access association
The following create-domain-name-access-association example creates a domain name access association between a private custom domain name and VPC endpoint.

```
aws apigateway create-domain-name-access-association \
    --domain-name-arn {{arn:aws:apigateway:us-west-2:123456789111:/domainnames/my.private.domain.tld+abcd1234}} \
    --access-association-source {{vpce-abcd1234efg}} \
    --access-association-source-type {{VPCE}}
```
Output:

```
{
    "domainNameAccessAssociationArn": "arn:aws:apigateway:us-west-2:123456789222:/domainnameaccessassociations/domainname/my.private.domain.tld/vpcesource/vpce-abcd1234efg",
    "accessAssociationSource": "vpce-abcd1234efg",
    "accessAssociationSourceType": "VPCE",
    "domainNameArn" : "arn:aws:apigateway:us-west-2:123456789111:/domainnames/private.example.com+abcd1234"
}
```
For more information, see [Custom domain names for private APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-private-custom-domains.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [CreateDomainNameAccessAssociation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/create-domain-name-access-association.html) in *AWS CLI Command Reference*.
