---
title: "API Gateway examples using AWS CLI: update-domain-name"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use API Gateway examples using AWS CLI: update-domain-name."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-32.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-34.md
---

# API Gateway examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use API Gateway examples using AWS CLI: update-domain-name.

## update-domain-name

<a name="api-gateway_UpdateDomainName_cli_topic"></a>

The following code example shows how to use update-domain-name.

AWS CLI
To change the certificate name for a custom domain name
The following update-domain-name example changes the certificate name for a custom domain.

```
aws apigateway update-domain-name \
    --domain-name {{api.domain.tld}} \
    --patch-operations op='replace',path='/certificateArn',value='arn:aws:acm:us-west-2:123456789012:certificate/CERTEXAMPLE123EXAMPLE'
```
Output:

```
{
    "domainName": "api.domain.tld",
    "distributionDomainName": "d123456789012.cloudfront.net",
    "certificateArn": "arn:aws:acm:us-west-2:123456789012:certificate/CERTEXAMPLE123EXAMPLE",
    "certificateUploadDate": 1462565487
}
```
For more information, see [Custom domain name for public REST APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/how-to-custom-domains.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [UpdateDomainName](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/update-domain-name.html) in *AWS CLI Command Reference*.

## update-integration-response

<a name="api-gateway_UpdateIntegrationResponse_cli_topic"></a>

The following code example shows how to use update-integration-response.

AWS CLI
Example 1: To change an integration response header to have a static mapping of '\*'
The following update-integration-response example changes an integration response header to have a static mapping of '\*'.

```
aws apigateway update-integration-response \
    --rest-api-id {{1234123412}} \
    --resource-id {{3gapai}} \
    --http-method {{GET}} \
    --status-code {{200}} \
    --patch-operations op='replace',path='/responseParameters/method.response.header.Access-Control-Allow-Origin',value='"'"'*'"'"'
```
Output:

```
{
    "statusCode": "200",
    "responseParameters": {
        "method.response.header.Access-Control-Allow-Origin": "'*'"
    }
}
```
Example 2: To remove an integration response header
The following update-integration-response example removes an integration response header.

```
aws apigateway update-integration-response \
    --rest-api-id {{1234123412}} \
    --resource-id {{3gapai}} \
    --http-method {{GET}} \
    --status-code {{200}} \
    --patch-operations op='remove',path='/responseParameters/method.response.header.Access-Control-Allow-Origin'
```
Output:

```
{
    "statusCode": "200"
}
```
For more information, see [Set up an integration response in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-integration-settings-integration-response.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [UpdateIntegrationResponse](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/update-integration-response.html) in *AWS CLI Command Reference*.
