---
title: "Amazon EC2 examples using AWS CLI: cancel-spot-instance-requests"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: cancel-spot-instance-requests."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-21.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-23.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: cancel-spot-instance-requests.

## cancel-spot-instance-requests

<a name="ec2_CancelSpotInstanceRequests_cli_topic"></a>

The following code example shows how to use cancel-spot-instance-requests.

AWS CLI
To cancel Spot Instance requests
The following cancel-spot-instance-requests example cancels a Spot Instance request.

```
aws ec2 cancel-spot-instance-requests \
    --spot-instance-request-ids {{sir-08b93456}}
```
Output:

```
{
    "CancelledSpotInstanceRequests": [
        {
            "State": "cancelled",
            "SpotInstanceRequestId": "sir-08b93456"
        }
    ]
}
```
For more information, see [Cancel a Spot Instance request](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-spot-instances-cancel.html) in the *Amazon EC2 User Guide*.
+  For API details, see [CancelSpotInstanceRequests](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/cancel-spot-instance-requests.html) in *AWS CLI Command Reference*.

## confirm-product-instance

<a name="ec2_ConfirmProductInstance_cli_topic"></a>

The following code example shows how to use confirm-product-instance.

AWS CLI
To confirm the product instance
The following confirm-product-instance example determines whether the specified product code is associated with the specified instance.

```
aws ec2 confirm-product-instance \
    --product-code {{774F4FF8}} \
    --instance-id {{i-1234567890abcdef0}}
```
Output:

```
{
    "OwnerId": "123456789012"
}
```
For more information, see [Paid AMIs in the AWS Marketplace for Amazon EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/paid-amis.html) in the *Amazon EC2 User Guide*.
+  For API details, see [ConfirmProductInstance](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/confirm-product-instance.html) in *AWS CLI Command Reference*.

## copy-fpga-image

<a name="ec2_CopyFpgaImage_cli_topic"></a>

The following code example shows how to use copy-fpga-image.

AWS CLI
To copy an Amazon FPGA image
The following copy-fpga-image example copies the specified AFI from the us-east-1 region to the current region (eu-west-1).

```
aws ec2 copy-fpga-image \
    --name {{copy-afi}} \
    --source-fpga-image-id {{afi-0d123e123bfc85abc}} \
    --source-region {{us-east-1}} \
    --region {{eu-west-1}}
```
Output:

```
{
    "FpgaImageId": "afi-06b12350a123fbabc"
}
```
For more information, see [Specifications for Amazon EC2 accelerated computing instances](https://docs.aws.amazon.com/ec2/latest/instancetypes/ac.html) in the *Amazon EC2 Instance Types Guide*.
+  For API details, see [CopyFpgaImage](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/copy-fpga-image.html) in *AWS CLI Command Reference*.
