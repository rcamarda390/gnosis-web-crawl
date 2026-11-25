---
title: "API Gateway examples using AWS CLI: put-rest-api (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use API Gateway examples using AWS CLI: put-rest-api (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-28.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-30.md
---

# API Gateway examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use API Gateway examples using AWS CLI: put-rest-api (cont. 1).

## put-rest-api (cont. 1)

```
{
    "id": "1234123412",
    "name": "MyAPI",
    "description": "API defined by a Swagger template",
    "createdDate": "2016-02-23T23:39:00+00:00",
    "version": "1.0",
    "apiKeySource": "HEADER",
    "endpointConfiguration": {
        "types": [
            "EDGE"
        ]
    },
    "disableExecuteApiEndpoint": false,
    "rootResourceId": "a1b2c3d4f5"
}
```
For more information, see [Import an OpenAPI file to update an existing API definition](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-import-api-update.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [PutRestApi](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/put-rest-api.html) in *AWS CLI Command Reference*.

## reject-domain-name-access-association

<a name="api-gateway_RejectDomainNameAccessAssociation_cli_topic"></a>

The following code example shows how to use reject-domain-name-access-association.

AWS CLI
To reject a domain name access association
The following reject-domain-name-access-association example rejects a domain name access association between a private custom domain name and VPC endpoint.

```
aws apigateway reject-domain-name-access-association \
    --domain-name-access-association-arn {{arn:aws:apigateway:us-west-2:123456789012:/domainnameaccessassociations/domainname/my.private.domain.tld/vpcesource/vpce-abcd1234efg}} \
    --domain-name-arn {{arn:aws:apigateway:us-west-2:123456789012:/domainnames/my.private.domain.tld+abcd1234}}
```
This command produces no output.
For more information, see [Custom domain names for private APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-private-custom-domains.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [RejectDomainNameAccessAssociation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/reject-domain-name-access-association.html) in *AWS CLI Command Reference*.

## test-invoke-authorizer

<a name="api-gateway_TestInvokeAuthorizer_cli_topic"></a>

The following code example shows how to use test-invoke-authorizer.

AWS CLI
To test invoke a request to a Custom Authorizer including the required header and value
The following test-invoke-authorizer example tests a request to a Custom Authorizer including the required header and value.

```
aws apigateway test-invoke-authorizer \
    --rest-api-id {{1234123412}} \
    --authorizer-id {{5yid1t}} \
    --headers Authorization='Value'
```
Output:

```
{
    "clientStatus": 0,
    "log": "Execution log for request a1b2c3d4-5678-90ab-cdef-EXAMPLE11111\nWed Feb 24 00:51:47 UTC 2016 : Starting authorizer: 5yid1t for request: a1b2c3d4-5678-90ab-cdef-EXAMPLE11111\nWed Feb 24 00:51:47 UTC 2016 : Successfully completed authorizer execution\n",
    "latency": 250,
    "principalId": "user",
    "policy": "{\"Version\":\"2012-10-17\",\"Statement\":[{\"Action\":\"execute-api:Invoke\",\"Effect\":\"Allow\",\"Resource\":\"arn:aws:execute-api:us-west-2:123456789012:1234123412/*/GET/\"}]}",
    "authorization": {
        "Authorization": [
            "Value"
        ]
    },
    "claims": {}
}
```
For more information, see [Use API Gateway Lambda authorizers](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-use-lambda-authorizer.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [TestInvokeAuthorizer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/test-invoke-authorizer.html) in *AWS CLI Command Reference*.
