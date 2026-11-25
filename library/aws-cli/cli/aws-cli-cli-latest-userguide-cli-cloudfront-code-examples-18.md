---
title: "CloudFront examples using AWS CLI: create-invalidation-for-distribution-tenant"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudfront_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudFront examples using AWS CLI: create-invalidation-for-distribution-tenant."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudfront-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudfront-code-examples-17.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudfront-code-examples-19.md
---

# CloudFront examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudfront_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudFront examples using AWS CLI: create-invalidation-for-distribution-tenant.

## create-invalidation-for-distribution-tenant

<a name="cloudfront_CreateInvalidationForDistributionTenant_cli_topic"></a>

The following code example shows how to use create-invalidation-for-distribution-tenant.

AWS CLI
To create a CloudFront invalidation for a distribution tenant
The following create-invalidation-for-distribution-tenant example creates an invalidation for all files in a CloudFront distribution tenant.

```
aws cloudfront create-invalidation-for-distribution-tenant \
    --id {{dt_2wjDZi3hD1ivOXf6rpZJO1AB}} \
    --invalidation-batch '{{{"Paths": {"Quantity": 1, "Items": ["/*"]}, "CallerReference": "invalidation-1783101622"}}}'
```
Output:

```
{
    "Location": "https://cloudfront.amazonaws.com/2020-05-31/distribution-tenant/dt_2wjDZi3hD1ivOXf6rpZJO1AB/invalidation/I2JGL2F1ZAA426PGG0YLLKABC",
    "Invalidation": {
        "Id": "I2JGL2F1ZAA426PGG0YLLKABC",
        "Status": "InProgress",
        "CreateTime": "2025-05-07T16:59:25.947000+00:00",
        "InvalidationBatch": {
            "Paths": {
                "Quantity": 1,
                "Items": [
                    "/*"
                ]
            },
            "CallerReference": "invalidation-1783101622"
        }
    }
}
```
For more information, see [Invalidate files to remove content](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Invalidation.html) in the *Amazon CloudFront Developer Guide*.
+  For API details, see [CreateInvalidationForDistributionTenant](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudfront/create-invalidation-for-distribution-tenant.html) in *AWS CLI Command Reference*.

## create-invalidation

<a name="cloudfront_CreateInvalidation_cli_topic"></a>

The following code example shows how to use create-invalidation.

AWS CLI
To create an invalidation for a CloudFront distribution
The following create-invalidation example creates an invalidation for the specified files in the specified CloudFront distribution.

```
aws cloudfront create-invalidation \
    --distribution-id {{EDFDVBD6EXAMPLE}} \
    --paths {{"/example-path/example-file.jpg"}} {{"/example-path/example-file2.png"}}
```
Output:

```
{
    "Location": "https://cloudfront.amazonaws.com/2019-03-26/distribution/EDFDVBD6EXAMPLE/invalidation/I1JLWSDAP8FU89",
    "Invalidation": {
        "Id": "I1JLWSDAP8FU89",
        "Status": "InProgress",
        "CreateTime": "2019-12-05T18:24:51.407Z",
        "InvalidationBatch": {
            "Paths": {
                "Quantity": 2,
                "Items": [
                    "/example-path/example-file2.png",
                    "/example-path/example-file.jpg"
                ]
            },
            "CallerReference": "cli-1575570291-670203"
        }
    }
}
```
In the previous example, the AWS CLI automatically generated a random CallerReference. To specify your own CallerReference, or to avoid passing the invalidation parameters as command line arguments, you can use a JSON file. The following example creates an invalidation for two files, by providing the invalidation parameters in a JSON file named inv-batch.json.

```
aws cloudfront create-invalidation \
    --distribution-id {{EDFDVBD6EXAMPLE}} \
    --invalidation-batch {{file://inv-batch.json}}
```
Contents of inv-batch.json:

```
{
    "Paths": {
        "Quantity": 2,
        "Items": [
            "/example-path/example-file.jpg",
            "/example-path/example-file2.png"
        ]
    },
    "CallerReference": "cli-example"
}
```
Output:
