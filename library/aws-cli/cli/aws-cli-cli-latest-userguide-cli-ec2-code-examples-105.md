---
title: "Amazon EC2 examples using AWS CLI: describe-bundle-tasks"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: describe-bundle-tasks."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-104.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-106.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: describe-bundle-tasks.

## describe-bundle-tasks

<a name="ec2_DescribeBundleTasks_cli_topic"></a>

The following code example shows how to use describe-bundle-tasks.

AWS CLI
To describe your bundle tasks
The following describe-bundle-tasks example describes all of your bundle tasks.

```
aws ec2 describe-bundle-tasks
```
Output:

```
{
    "BundleTasks": [
        {
            "UpdateTime": "2015-09-15T13:26:54.000Z",
            "InstanceId": "i-1234567890abcdef0",
            "Storage": {
                "S3": {
                    "Prefix": "winami",
                    "Bucket": "amzn-s3-demo-bucket"
                }
            },
            "State": "bundling",
            "StartTime": "2015-09-15T13:24:35.000Z",
            "Progress": "3%",
            "BundleId": "bun-2a4e041c"
        }
    ]
}
```
For more information, see [Create an Amazon S3-backed AMI](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/creating-an-ami-instance-store.html) in the *Amazon EC2 User Guide*.
+  For API details, see [DescribeBundleTasks](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-bundle-tasks.html) in *AWS CLI Command Reference*.

## describe-byoip-cidrs

<a name="ec2_DescribeByoipCidrs_cli_topic"></a>

The following code example shows how to use describe-byoip-cidrs.

AWS CLI
To describe your provisioned address ranges
The following describe-byoip-cidrs example displays details about the public IPv4 address ranges that you provisioned for use by AWS.

```
aws ec2 describe-byoip-cidrs \
    --max-results {{5}}
```
Output:

```
{
    "ByoipCidrs": [
        {
            "Cidr": "203.0.113.25/24",
            "StatusMessage": "ipv4pool-ec2-1234567890abcdef0",
            "State": "provisioned"
        }
    ]
}
```
For more information, see [Bring your own IP addresses (BYOIP) to Amazon EC2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-byoip.html) in the *Amazon EC2 User Guide*.
+  For API details, see [DescribeByoipCidrs](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-byoip-cidrs.html) in *AWS CLI Command Reference*.

## describe-capacity-reservation-fleets

<a name="ec2_DescribeCapacityReservationFleets_cli_topic"></a>

The following code example shows how to use describe-capacity-reservation-fleets.

AWS CLI
To view a Capacity Reservation Fleet
The following describe-capacity-reservation-fleets example lists configuration and capacity information for the specified Capacity Reservation Fleet. It also lists details about the individual Capacity Reservations that are inside the Fleet.

```
aws ec2 describe-capacity-reservation-fleets \
    --capacity-reservation-fleet-ids {{crf-abcdef01234567890}}
```
Output:
