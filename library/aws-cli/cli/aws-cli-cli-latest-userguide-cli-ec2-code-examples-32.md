---
title: "Amazon EC2 examples using AWS CLI: create-fpga-image"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: create-fpga-image."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-31.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-33.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: create-fpga-image.

## create-fpga-image

<a name="ec2_CreateFpgaImage_cli_topic"></a>

The following code example shows how to use create-fpga-image.

AWS CLI
To create an Amazon FPGA image
The following create-fpga-image example creates an AFI from the specified tarball in the specified bucket.

```
aws ec2 create-fpga-image \
    --name {{my-afi}} \
    --description {{test-afi}} \
    --input-storage-location {{Bucket=my-fpga-bucket,Key=dcp/17_12_22-103226.Developer_CL.tar}} \
    --logs-storage-location {{Bucket=my-fpga-bucket,Key=logs}}
```
Output:

```
{
    "FpgaImageId": "afi-0d123e123bfc85abc",
    "FpgaImageGlobalId": "agfi-123cb27b5e84a0abc"
}
```
For more information, see [Specifications for Amazon EC2 accelerated computing instances](https://docs.aws.amazon.com/ec2/latest/instancetypes/ac.html) in the *Amazon EC2 Instance Types Guide*.
+  For API details, see [CreateFpgaImage](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-fpga-image.html) in *AWS CLI Command Reference*.

## create-image

<a name="ec2_CreateImage_cli_topic"></a>

The following code example shows how to use create-image.

AWS CLI
Example 1: To create an AMI from an Amazon EBS-backed instance
The following create-image example creates an AMI from the specified instance.

```
aws ec2 create-image \
    --instance-id {{i-1234567890abcdef0}} \
    --name {{"My server"}} \
    --description {{"An AMI for my server"}}
```
Output:

```
{
    "ImageId": "ami-abcdef01234567890"
}
```
For more information about specifying a block device mapping for your AMI, see [Specifying a block device mapping for an AMI](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/block-device-mapping-concepts.html) in the *Amazon EC2 User Guide*.
Example 2: To create an AMI from an Amazon EBS-backed instance without reboot
The following create-image example creates an AMI and sets the --no-reboot parameter, so that the instance is not rebooted before the image is created.

```
aws ec2 create-image \
    --instance-id {{i-1234567890abcdef0}} \
    --name {{"My server"}} \
    --no-reboot
```
Output:

```
{
    "ImageId": "ami-abcdef01234567890"
}
```
For more information about specifying a block device mapping for your AMI, see [Specifying a block device mapping for an AMI](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/block-device-mapping-concepts.html) in the *Amazon EC2 User Guide*.
Example 3: To tag an AMI and snapshots on creation
The following create-image example creates an AMI, and tags the AMI and the snapshots with the same tag cost-center=cc123.

```
aws ec2 create-image \
    --instance-id {{i-1234567890abcdef0}} \
    --name {{"My server"}} \
    --tag-specifications {{"ResourceType=image,Tags=[{Key=cost-center,Value=cc123}]"}} {{"ResourceType=snapshot,Tags=[{Key=cost-center,Value=cc123}]"}}
```
Output:

## create-image (cont. 1)

```
{
    "ImageId": "ami-abcdef01234567890"
}
```
For more information about tagging your resources on creation, see [Add tags on resource creation](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_Tags.html) in the *Amazon EC2 User Guide*.
+  For API details, see [CreateImage](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-image.html) in *AWS CLI Command Reference*.
