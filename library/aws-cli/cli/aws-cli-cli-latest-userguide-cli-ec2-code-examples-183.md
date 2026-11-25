---
title: "Amazon EC2 examples using AWS CLI: describe-spot-datafeed-subscription"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: describe-spot-datafeed-subscription."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-182.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-184.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: describe-spot-datafeed-subscription.

## describe-spot-datafeed-subscription

<a name="ec2_DescribeSpotDatafeedSubscription_cli_topic"></a>

The following code example shows how to use describe-spot-datafeed-subscription.

AWS CLI
To describe Spot Instance datafeed subscription for an account
The following describe-spot-datafeed-subscription example describes the data feed for the account.

```
aws ec2 describe-spot-datafeed-subscription
```
Output:

```
{
    "SpotDatafeedSubscription": {
        "OwnerId": "123456789012",
        "Prefix": "spotdata",
        "Bucket": "amzn-s3-demo-bucket",
        "State": "Active"
    }
}
```
For more information, see [Track your Spot Instance costs using the Spot Instance data feed](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-data-feeds.html) in the *Amazon EC2 User Guide*.
+  For API details, see [DescribeSpotDatafeedSubscription](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-spot-datafeed-subscription.html) in *AWS CLI Command Reference*.

## describe-spot-fleet-instances

<a name="ec2_DescribeSpotFleetInstances_cli_topic"></a>

The following code example shows how to use describe-spot-fleet-instances.

AWS CLI
To describe the Spot Instances associated with a Spot fleet
The following describe-spot-fleet-instances example lists the Spot instances associated with the specified Spot fleet.

```
aws ec2 describe-spot-fleet-instances \
    --spot-fleet-request-id {{sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE}}
```
Output:

```
{
    "ActiveInstances": [
        {
            "InstanceId": "i-1234567890abcdef0",
            "InstanceType": "m3.medium",
            "SpotInstanceRequestId": "sir-08b93456"
        }
    ],
    "SpotFleetRequestId": "sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE"
}
```
For more information, see [Describe a Spot Fleet request, its instances, and event history](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/manage-spot-fleet.html) in the *Amazon EC2 User Guide*.
+  For API details, see [DescribeSpotFleetInstances](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-spot-fleet-instances.html) in *AWS CLI Command Reference*.

## describe-spot-fleet-request-history

<a name="ec2_DescribeSpotFleetRequestHistory_cli_topic"></a>

The following code example shows how to use describe-spot-fleet-request-history.

AWS CLI
To describe Spot fleet history
The following describe-spot-fleet-request-history example returns the history for the specified Spot fleet starting at the specified time.

```
aws ec2 describe-spot-fleet-request-history \
    --spot-fleet-request-id {{sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE}} \
    --start-time {{2015-05-26T00:00:00Z}}
```
The following example output shows the successful launches of two Spot Instances for the Spot fleet.
Output:
