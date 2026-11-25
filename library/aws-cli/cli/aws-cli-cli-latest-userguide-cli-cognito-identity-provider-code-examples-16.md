---
title: "Amazon Cognito Identity Provider examples using AWS CLI: create-user-pool-client (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Cognito Identity Provider examples using AWS CLI: create-user-pool-client (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-15.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-17.md
---

# Amazon Cognito Identity Provider examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Cognito Identity Provider examples using AWS CLI: create-user-pool-client (cont. 2).

## create-user-pool-client (cont. 2)

For more information, see [Application-specific settings with app clients](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-client-apps.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [CreateUserPoolClient](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/create-user-pool-client.html) in *AWS CLI Command Reference*.

## create-user-pool-domain

<a name="cognito-identity-provider_CreateUserPoolDomain_cli_topic"></a>

The following code example shows how to use create-user-pool-domain.

AWS CLI
Example 1: To create a user pool domain
The following create-user-pool-domain example creates a new custom domain.

```
aws cognito-idp create-user-pool-domain \
    --user-pool-id {{us-west-2_EXAMPLE}} \
    --domain {{auth.example.com}} \
    --custom-domain-config {{CertificateArn=arn:aws:acm:us-east-1:123456789012:certificate/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:

```
{
    "CloudFrontDomain": "example1domain.cloudfront.net"
}
```
For more information, see [Configuring a user pool domain](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-assign-domain.html) in the *Amazon Cognito Developer Guide*.
Example 2: To create a user pool domain
The following create-user-pool-domain example creates a new domain with a service-owned prefix.

```
aws cognito-idp create-user-pool-domain \
    --user-pool-id {{us-west-2_EXAMPLE2}} \
    --domain {{mydomainprefix}}
```
Output:

```
{
    "ManagedLoginVersion": 1
}
```
For more information, see [Configuring a user pool domain](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-assign-domain.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [CreateUserPoolDomain](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/create-user-pool-domain.html) in *AWS CLI Command Reference*.

## create-user-pool

<a name="cognito-identity-provider_CreateUserPool_cli_topic"></a>

The following code example shows how to use create-user-pool.

AWS CLI
Example 1: To create a minimally configured user pool
The following create-user-pool example creates a user pool named MyUserPool using default values. There are no required attributes and no application clients. MFA and advanced security is disabled.

```
aws cognito-idp create-user-pool \
    --pool-name {{MyUserPool}}
```
Output:
