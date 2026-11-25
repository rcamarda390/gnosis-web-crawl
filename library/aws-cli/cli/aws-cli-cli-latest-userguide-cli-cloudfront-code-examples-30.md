---
title: "CloudFront examples using AWS CLI: get-invalidation-for-distribution-tenant"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudfront_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudFront examples using AWS CLI: get-invalidation-for-distribution-tenant."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudfront-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudfront-code-examples-29.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudfront-code-examples-31.md
---

# CloudFront examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudfront_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudFront examples using AWS CLI: get-invalidation-for-distribution-tenant.

## get-invalidation-for-distribution-tenant

<a name="cloudfront_GetInvalidationForDistributionTenant_cli_topic"></a>

The following code example shows how to use get-invalidation-for-distribution-tenant.

AWS CLI
To get an invalidation for a distribution tenant
The following get-invalidation-for-distribution-tenant example gets information about an invalidation for a distribution tenant.

```
aws cloudfront get-invalidation-for-distribution-tenant \
    --distribution-tenant-id {{dt_2wjDZi3hD1ivOXf6rpZJOSNE1AB}} \
    --id {{I4CU23QAPKMUDUU06F9OFGFABC}}
```
Output:

```
{
    "Invalidation": {
        "Id": "I4CU23QAPKMUDUU06F9OFGFABC",
        "Status": "Completed",
        "CreateTime": "2025-05-06T15:46:12.824000+00:00",
        "InvalidationBatch": {
            "Paths": {
                "Quantity": 2,
                "Items": [
                    "/example/invalidation",
                    "/more/invalidations"
                ]
            },
            "CallerReference": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
        }
    }
}
```
For more information, see [Invalidate files to remove content](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Invalidation.html) in the *Amazon CloudFront Developer Guide*.
+  For API details, see [GetInvalidationForDistributionTenant](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudfront/get-invalidation-for-distribution-tenant.html) in *AWS CLI Command Reference*.

## get-invalidation

<a name="cloudfront_GetInvalidation_cli_topic"></a>

The following code example shows how to use get-invalidation.

AWS CLI
To get a CloudFront invalidation
The following get-invalidation example gets the invalidation with the ID I2J0I21PCUYOIK for the CloudFront distribution with the ID EDFDVBD6EXAMPLE.

```
aws cloudfront get-invalidation \
    --id {{I2J0I21PCUYOIK}} \
    --distribution-id {{EDFDVBD6EXAMPLE}}
```
Output:

```
{
    "Invalidation": {
        "Status": "Completed",
        "InvalidationBatch": {
            "Paths": {
                "Items": [
                    "/example-path/example-file.jpg",
                    "/example-path/example-file-2.jpg"
                ],
                "Quantity": 2
            },
            "CallerReference": "cli-example"
        },
        "Id": "I2J0I21PCUYOIK",
        "CreateTime": "2019-12-05T18:40:49.413Z"
    }
}
```
For more information, see [Invalidate files to remove content](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Invalidation.html) in the *Amazon CloudFront Developer Guide*.
+  For API details, see [GetInvalidation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudfront/get-invalidation.html) in *AWS CLI Command Reference*.
