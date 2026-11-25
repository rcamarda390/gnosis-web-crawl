---
title: "CloudFront examples using AWS CLI: delete-cloud-front-origin-access-identity"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudfront_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudFront examples using AWS CLI: delete-cloud-front-origin-access-identity."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudfront-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudfront-code-examples-19.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudfront-code-examples-21.md
---

# CloudFront examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudfront_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudFront examples using AWS CLI: delete-cloud-front-origin-access-identity.

## delete-cloud-front-origin-access-identity

<a name="cloudfront_DeleteCloudFrontOriginAccessIdentity_cli_topic"></a>

The following code example shows how to use delete-cloud-front-origin-access-identity.

AWS CLI
To delete a CloudFront origin access identity
The following delete-cloud-front-origin-access-identity example deletes the origin access identity (OAI) with the ID E74FTE3AEXAMPLE. To delete an OAI, you must have the OAI's ID and ETag. The OAI ID is returned in the output of the create-cloud-front-origin-access-identity and list-cloud-front-origin-access-identities commands. To get the ETag, use the get-cloud-front-origin-access-identity or get-cloud-front-origin-access-identity-config command. Use the --if-match option to provide the OAI's ETag.

```
aws cloudfront delete-cloud-front-origin-access-identity \
    --id {{E74FTE3AEXAMPLE}} \
    --if-match {{E2QWRUHEXAMPLE}}
```
This command produces no output.
When successful, this command has no output.
For more information, see [Restrict access to an Amazon S3 origin](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html) in the *Amazon CloudFront Developer Guide*.
+  For API details, see [DeleteCloudFrontOriginAccessIdentity](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudfront/delete-cloud-front-origin-access-identity.html) in *AWS CLI Command Reference*.

## delete-connection-group

<a name="cloudfront_DeleteConnectionGroup_cli_topic"></a>

The following code example shows how to use delete-connection-group.

AWS CLI
To delete a connection group
The following delete-connection-group example deletes a connection group. The connection group must be disabled and can't be associated with any CloudFront resources.

```
aws cloudfront delete-connection-group \
    --id {{cg_2wjLpjbHkLUdhWAjHllcOeABC}} \
    --if-match {{ETVPDKIKX0DABC}}
```
This command produces no output.
For more information about managing connection groups, see [Create custom connection group (optional)](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/custom-connection-group.html) in the *Amazon CloudFront Developer Guide*.
+  For API details, see [DeleteConnectionGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudfront/delete-connection-group.html) in *AWS CLI Command Reference*.

## delete-distribution-tenant

<a name="cloudfront_DeleteDistributionTenant_cli_topic"></a>

The following code example shows how to use delete-distribution-tenant.

AWS CLI
To delete a distribution tenant
The following delete-distribution-tenant example deletes a distribution tenant with ETag ETVPDKIKX0DABC. The distribution tenant must be disabled and can't be associated with any CloudFront resources.

```
aws cloudfront delete-distribution-tenant \
    --id {{dt_2wjMUbg3NHZEQ7OfoalP5zi1AB}} \
    --if-match {{ETVPDKIKX0DABC}}
```
This command produces no output.
For more information, see [Delete a distribution](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/HowToDeleteDistribution.html) in the *Amazon CloudFront Developer Guide*.
+  For API details, see [DeleteDistributionTenant](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudfront/delete-distribution-tenant.html) in *AWS CLI Command Reference*.
