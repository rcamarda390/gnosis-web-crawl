---
title: "CloudFront examples using AWS CLI: delete-public-key"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudfront_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudFront examples using AWS CLI: delete-public-key."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudfront-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudfront-code-examples-21.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudfront-code-examples-23.md
---

# CloudFront examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudfront_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudFront examples using AWS CLI: delete-public-key.

## delete-public-key

<a name="cloudfront_DeletePublicKey_cli_topic"></a>

The following code example shows how to use delete-public-key.

AWS CLI
To delete a CloudFront public key
The following delete-public-key example deletes the CloudFront public key with the ID KDFB19YGCR002. To delete a public key, you must have its ID and ETag. The ID is returned in the output of the create-public-key and list-public-keys commands. To get the ETag, use the get-public-key or get-public-key-config command. Use the --if-match option to provide the public key's ETag.

```
aws cloudfront delete-public-key \
    --id {{KDFB19YGCR002}} \
    --if-match {{E2QWRUHEXAMPLE}}
```
This command produces no output.
When successful, this command has no output.
For more information, see [Use field-level encryption to help protect sensitive data](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/field-level-encryption.html) in the *Amazon CloudFront Developer Guide*.
+  For API details, see [DeletePublicKey](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudfront/delete-public-key.html) in *AWS CLI Command Reference*.

## disassociate-distribution-tenant-web-acl

<a name="cloudfront_DisassociateDistributionTenantWebAcl_cli_topic"></a>

The following code example shows how to use disassociate-distribution-tenant-web-acl.

AWS CLI
To disassociate a web ACL from a distribution tenant
The following disassociate-distribution-tenant-web-acl example disassociates a web ACL from a distribution tenant with ETag E1PA6795UKMABC.

```
aws cloudfront disassociate-distribution-tenant-web-acl \
    --id {{dt_2wjDZi3hD1ivOXf6rpZJOSNE1AB}} \
    --if-match {{E1PA6795UKMABC}}
```
Output:

```
{
    "ETag": "E13V1IB3VIYABC",
    "Id": "dt_2wjDZi3hD1ivOXf6rpZJOSNE1AB"
}
```
For more information, see [Disable AWS WAF security protections](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/disable-waf.html) in the *Amazon CloudFront Developer Guide*.
+  For API details, see [DisassociateDistributionTenantWebAcl](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudfront/disassociate-distribution-tenant-web-acl.html) in *AWS CLI Command Reference*.

## disassociate-distribution-web-acl

<a name="cloudfront_DisassociateDistributionWebAcl_cli_topic"></a>

The following code example shows how to use disassociate-distribution-web-acl.

AWS CLI
To disassociate a web ACL from a CloudFront distribution
The following disassociate-distribution-web-acl example removes the association between a web ACL and a CloudFront distribution with ETag E13V1IB3VIYABC.

```
aws cloudfront disassociate-distribution-web-acl \
    --id {{E1XNX8R2GOAABC}} \
    --if-match {{EEZQ9Z24VM1ABC}}
```
Output:

```
{
    "ETag": "E2YWS1C2J3OABC",
    "Id": "E1XNX8R2GOAABC"
}
```
For more information, see [Disable AWS WAF security protections](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/disable-waf.html) in the *Amazon CloudFront Developer Guide*.
+  For API details, see [DisassociateDistributionWebAcl](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudfront/disassociate-distribution-web-acl.html) in *AWS CLI Command Reference*.
