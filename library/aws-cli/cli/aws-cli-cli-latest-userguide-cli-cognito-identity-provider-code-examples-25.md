---
title: "Amazon Cognito Identity Provider examples using AWS CLI: describe-user-pool-client (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Cognito Identity Provider examples using AWS CLI: describe-user-pool-client (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-24.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-26.md
---

# Amazon Cognito Identity Provider examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Cognito Identity Provider examples using AWS CLI: describe-user-pool-client (cont. 2).

## describe-user-pool-client (cont. 2)

+  For API details, see [DescribeUserPoolClient](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/describe-user-pool-client.html) in *AWS CLI Command Reference*.

## describe-user-pool-domain

<a name="cognito-identity-provider_DescribeUserPoolDomain_cli_topic"></a>

The following code example shows how to use describe-user-pool-domain.

AWS CLI
To describe a user pool client
The following describe-user-pool-domain example describes a user pool domain named my-domain.

```
aws cognito-idp describe-user-pool-domain \
    --domain {{my-domain}}
```
Output:

```
{
    "DomainDescription": {
        "UserPoolId": "us-west-2_aaaaaaaaa",
        "AWSAccountId": "123456789012",
        "Domain": "my-domain",
        "S3Bucket": "aws-cognito-prod-pdx-assets",
        "CloudFrontDistribution": "aaaaaaaaaaaaa.cloudfront.net",
        "Version": "20190128175402",
        "Status": "ACTIVE",
        "CustomDomainConfig": {}
    }
}
```
For more information, see [Configuring a user pool domain](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-assign-domain.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [DescribeUserPoolDomain](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/describe-user-pool-domain.html) in *AWS CLI Command Reference*.

## describe-user-pool

<a name="cognito-identity-provider_DescribeUserPool_cli_topic"></a>

The following code example shows how to use describe-user-pool.

AWS CLI
To describe a user pool
The following describe-user-pool example describes a user pool with the user pool id us-west-2\_EXAMPLE.

```
aws cognito-idp describe-user-pool \
    --user-pool-id {{us-west-2_EXAMPLE}}
```
Output:
