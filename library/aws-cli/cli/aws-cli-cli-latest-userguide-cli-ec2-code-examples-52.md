---
title: "Amazon EC2 examples using AWS CLI: create-snapshots (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: create-snapshots (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-51.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-53.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: create-snapshots (cont. 2).

## create-snapshots (cont. 2)

```
aws ec2 create-snapshots \
    --instance-specification {{InstanceId=i-1234567890abcdef0}} \
    --tag-specifications '{{ResourceType=snapshot,Tags=[{Key=Name,Value=backup},{Key=costcenter,Value=123}]}}'
```
Output:

```
{
    "Snapshots": [
        {
            "Description": "",
            "Tags": [
                {
                    "Key": "Name",
                    "Value": "backup"
                },
                {
                    "Key": "costcenter",
                    "Value": "123"
                }
            ],
            "Encrypted": false,
            "VolumeId": "vol-0a01d2d5a34697479",
            "State": "pending",
            "VolumeSize": 16,
            "StartTime": "2019-08-05T17:05:12.000Z",
            "Progress": "",
            "OwnerId": "123456789012",
            "SnapshotId": "snap-01234567890abcdef"
        },
        {
            "Description": "",
            "Tags": [
                {
                    "Key": "Name",
                    "Value": "backup"
                },
                {
                    "Key": "costcenter",
                    "Value": "123"
                }
            ],
            "Encrypted": false,
            "VolumeId": "vol-02d0d4947008cb1a2",
            "State": "pending",
            "VolumeSize": 20,
            "StartTime": "2019-08-05T17:05:12.000Z",
            "Progress": "",
            "OwnerId": "123456789012",
            "SnapshotId": "snap-0fedcba9876543210"
        }
    ]
}
```
For more information, see [Create Amazon EBS snapshots](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-creating-snapshot.html) in the *Amazon EBS User Guide*.
+  For API details, see [CreateSnapshots](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-snapshots.html) in *AWS CLI Command Reference*.

## create-spot-datafeed-subscription

<a name="ec2_CreateSpotDatafeedSubscription_cli_topic"></a>

The following code example shows how to use create-spot-datafeed-subscription.

AWS CLI
To create a Spot Instance data feed
The following create-spot-datafeed-subscription example creates a Spot Instance data feed.

```
aws ec2 create-spot-datafeed-subscription \
    --bucket {{amzn-s3-demo-bucket}} \
    --prefix {{spot-data-feed}}
```
Output:

```
{
    "SpotDatafeedSubscription": {
        "Bucket": "amzn-s3-demo-bucket",
        "OwnerId": "123456789012",
        "Prefix": "spot-data-feed",
        "State": "Active"
    }
}
```
The data feed is stored in the Amazon S3 bucket that you specified. The file names for this data feed have the following format.

```
amzn-s3-demo-bucket.s3.amazonaws.com/spot-data-feed/123456789012.YYYY-MM-DD-HH.n.abcd1234.gz
```
For more information, see [Track your Spot Instance costs using the Spot Instance data feed](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-data-feeds.html) in the *Amazon EC2 User Guide*.
+  For API details, see [CreateSpotDatafeedSubscription](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-spot-datafeed-subscription.html) in *AWS CLI Command Reference*.

## create-store-image-task

<a name="ec2_CreateStoreImageTask_cli_topic"></a>

The following code example shows how to use create-store-image-task.

AWS CLI
To store an AMI in an S3 bucket
The following create-store-image-task example stores an AMI in an S3 bucket. Specify the ID of the AMI and the name of the S3 bucket in which to store the AMI.

```
aws ec2 create-store-image-task \
    --image-id {{ami-1234567890abcdef0}} \
    --bucket {{amzn-s3-demo-bucket}}
```
Output:

```
{
    "ObjectKey": "ami-1234567890abcdef0.bin"
}
```
For more information, see [Store and restore an AMI using S3](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ami-store-restore.html) in the *Amazon EC2 User Guide*.
+  For API details, see [CreateStoreImageTask](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-store-image-task.html) in *AWS CLI Command Reference*.
