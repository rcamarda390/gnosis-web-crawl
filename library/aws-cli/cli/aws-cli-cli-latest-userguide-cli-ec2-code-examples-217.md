---
title: "Amazon EC2 examples using AWS CLI: disable-address-transfer"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: disable-address-transfer."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-216.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-218.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: disable-address-transfer.

## disable-address-transfer

<a name="ec2_DisableAddressTransfer_cli_topic"></a>

The following code example shows how to use disable-address-transfer.

AWS CLI
To disable an Elastic IP address transfer
The following disable-address-transfer example disables Elastic IP address transfer for the specified Elastic IP address.

```
aws ec2 disable-address-transfer \
    --allocation-id {{eipalloc-09ad461b0d03f6aaf}}
```
Output:

```
{
    "AddressTransfer": {
        "PublicIp": "100.21.184.216",
        "AllocationId": "eipalloc-09ad461b0d03f6aaf",
        "AddressTransferStatus": "disabled"
    }
}
```
For more information, see [Transfer Elastic IP addresses](https://docs.aws.amazon.com/vpc/latest/userguide/WorkWithEIPs.html#transfer-EIPs-intro) in the *Amazon VPC User Guide*.
+  For API details, see [DisableAddressTransfer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/disable-address-transfer.html) in *AWS CLI Command Reference*.

## disable-aws-network-performance-metric-subscription

<a name="ec2_DisableAwsNetworkPerformanceMetricSubscription_cli_topic"></a>

The following code example shows how to use disable-aws-network-performance-metric-subscription.

AWS CLI
To disable a metric subscription
The following disable-aws-network-performance-metric-subscription example disables the monitoring of aggregate network latency between the specified source and destination Regions.

```
aws ec2 disable-aws-network-performance-metric-subscription \
    --source {{us-east-1}} \
    --destination {{eu-west-1}} \
    --metric {{aggregate-latency}} \
    --statistic {{p50}}
```
Output:

```
{
    "Output": true
}
```
For more information, see [Manage CloudWatch subscriptions using the CLI](https://docs.aws.amazon.com/network-manager/latest/infrastructure-performance/getting-started-nmip-cli.html) in the *Infrastructure Performance User Guide*.
+  For API details, see [DisableAwsNetworkPerformanceMetricSubscription](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/disable-aws-network-performance-metric-subscription.html) in *AWS CLI Command Reference*.

## disable-ebs-encryption-by-default

<a name="ec2_DisableEbsEncryptionByDefault_cli_topic"></a>

The following code example shows how to use disable-ebs-encryption-by-default.

AWS CLI
To disable EBS encryption by default
The following disable-ebs-encryption-by-default example disables EBS encryption by default for your AWS account in the current Region.

```
aws ec2 disable-ebs-encryption-by-default
```
Output:

```
{
    "EbsEncryptionByDefault": false
}
```
For more information, see [Enable Amazon EBS encryption by default](https://docs.aws.amazon.com/ebs/latest/userguide/encryption-by-default.html) in the *Amazon EBS User Guide*.
+  For API details, see [DisableEbsEncryptionByDefault](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/disable-ebs-encryption-by-default.html) in *AWS CLI Command Reference*.
