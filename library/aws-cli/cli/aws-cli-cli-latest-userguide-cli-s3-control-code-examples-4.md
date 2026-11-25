---
title: "Amazon S3 Control examples using AWS CLI: get-multi-region-access-point-routes"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3-control_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 Control examples using AWS CLI: get-multi-region-access-point-routes."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-control-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-control-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-control-code-examples-5.md
---

# Amazon S3 Control examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3-control_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 Control examples using AWS CLI: get-multi-region-access-point-routes.

## get-multi-region-access-point-routes

<a name="s3-control_GetMultiRegionAccessPointRoutes_cli_topic"></a>

The following code example shows how to use get-multi-region-access-point-routes.

AWS CLI
To query the current Multi-Region Access Point route configuration
The following get-multi-region-access-point-routes example returns the current routing configuration for the specified Multi-Region Access Point.

```
aws s3control get-multi-region-access-point-routes \
    --region {{Region}} \
    --account-id {{123456789012}} \
    --mrap {{MultiRegionAccessPoint_ARN}}
```
Output:

```
{
    "Mrap": "arn:aws:s3::123456789012:accesspoint/0000000000000.mrap",
    "Routes": [
        {
            "Bucket": "amzn-s3-demo-bucket1",
            "Region": "ap-southeast-2",
            "TrafficDialPercentage": 100
        },
        {
            "Bucket": "amzn-s3-demo-bucket2",
            "Region": "us-west-1",
            "TrafficDialPercentage": 0
        }
    ]
}
```
For more information, see [Using Amazon S3 Multi-Region Access Point failover controls](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingFailover.html) in the *Amazon S3 User Guide*.
+  For API details, see [GetMultiRegionAccessPointRoutes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3control/get-multi-region-access-point-routes.html) in *AWS CLI Command Reference*.

## get-public-access-block

<a name="s3-control_GetPublicAccessBlock_cli_topic"></a>

The following code example shows how to use get-public-access-block.

AWS CLI
To list public block access settings for an account
The following get-public-access-block example displays the block public access settings for the specified account.

```
aws s3control get-public-access-block \
    --account-id {{123456789012}}
```
Output:

```
{
    "PublicAccessBlockConfiguration": {
        "BlockPublicPolicy": true,
        "RestrictPublicBuckets": true,
        "IgnorePublicAcls": true,
        "BlockPublicAcls": true
    }
}
```
For more information, see [Configuring block public access settings for your account](https://docs.aws.amazon.com/AmazonS3/latest/userguide/configuring-block-public-access-account.html) in the *Amazon S3 User Guide*.
+  For API details, see [GetPublicAccessBlock](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3control/get-public-access-block.html) in *AWS CLI Command Reference*.

## list-access-points

<a name="s3-control_ListAccessPoints_cli_topic"></a>

The following code example shows how to use list-access-points.

AWS CLI
Example 1: To retrieve a list of all access points for an account
The following list-access-points example displays a list of all access points attached to buckets owned by account 123456789012.

```
aws s3control list-access-points \
    --account-id {{123456789012}}
```
Output:

```
{
    "AccessPointList": [
        {
            "Name": "finance-ap",
            "NetworkOrigin": "Internet",
            "Bucket": "amzn-s3-demo-bucket1"
        },
        {
            "Name": "managers-ap",
            "NetworkOrigin": "Internet",
            "Bucket": "amzn-s3-demo-bucket1"
        },
        {
            "Name": "private-network-ap",
            "NetworkOrigin": "VPC",
            "VpcConfiguration": {
                "VpcId": "1a2b3c"
            },
            "Bucket": "amzn-s3-demo-bucket1"
        },
        {
            "Name": "customer-ap",
            "NetworkOrigin": "Internet",
            "Bucket": "amzn-s3-demo-bucket2"
        },
        {
            "Name": "public-ap",
            "NetworkOrigin": "Internet",
            "Bucket": "amzn-s3-demo-bucket2"
        }
    ]
}
```
Example 2: To retrieve a list of all access points for a bucket
The following list-access-points example retrieves a list of all access points attached to the bucket amzn-s3-demo-bucket2 owned by account 123456789012.

```
aws s3control list-access-points \
    --account-id {{123456789012}} \
    --bucket {{amzn-s3-demo-bucket2}}
```
Output:
