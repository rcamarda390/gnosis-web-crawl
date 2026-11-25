---
title: "Amazon EC2 examples using AWS CLI: modify-ebs-default-kms-key-id"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: modify-ebs-default-kms-key-id."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-258.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-260.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: modify-ebs-default-kms-key-id.

## modify-ebs-default-kms-key-id

<a name="ec2_ModifyEbsDefaultKmsKeyId_cli_topic"></a>

The following code example shows how to use modify-ebs-default-kms-key-id.

AWS CLI
To set your default CMK for EBS encryption
The following modify-ebs-default-kms-key-id example sets the specified CMK as the default CMK for EBS encryption for your AWS account in the current Region.

```
aws ec2 modify-ebs-default-kms-key-id \
    --kms-key-id {{alias/my-cmk}}
```
Output:

```
{
    "KmsKeyId": "arn:aws:kms:us-west-2:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Enable Amazon EBS encryption by default](https://docs.aws.amazon.com/ebs/latest/userguide/encryption-by-default.html) in the *Amazon EBS User Guide*.
+  For API details, see [ModifyEbsDefaultKmsKeyId](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-ebs-default-kms-key-id.html) in *AWS CLI Command Reference*.

## modify-fleet

<a name="ec2_ModifyFleet_cli_topic"></a>

The following code example shows how to use modify-fleet.

AWS CLI
To scale an EC2 Fleet
The following modify-fleet example modifies the target capacity of the specified EC2 Fleet. If the specified value is greater than the current capacity, the EC2 Fleet launches additional instances. If the specified value is less than the current capacity, the EC2 Fleet cancels any open requests and if the termination policy is terminate, the EC2 fleet terminates any instances that exceed the new target capacity.

```
aws ec2 modify-fleet \
    --fleet-id {{fleet-12a34b55-67cd-8ef9-ba9b-9208dEXAMPLE}} \
    --target-capacity-specification {{TotalTargetCapacity=5}}
```
Output:

```
{
    "Return": true
}
```
For more information, see [Manage an EC2 Fleet](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/manage-ec2-fleet.html) in the *Amazon EC2 User Guide*.
+  For API details, see [ModifyFleet](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-fleet.html) in *AWS CLI Command Reference*.

## modify-fpga-image-attribute

<a name="ec2_ModifyFpgaImageAttribute_cli_topic"></a>

The following code example shows how to use modify-fpga-image-attribute.

AWS CLI
To modify the attributes of an Amazon FPGA image
The following modify-fpga-image-attribute example adds load permissions for account ID 123456789012 for the specified AFI.

```
aws ec2 modify-fpga-image-attribute \
    --attribute {{loadPermission}} \
    --fpga-image-id {{afi-0d123e123bfc85abc}} \
    --load-permission {{Add=[{UserId=123456789012}]}}
```
Output:

```
{
    "FpgaImageAttribute": {
        "FpgaImageId": "afi-0d123e123bfc85abc",
        "LoadPermissions": [
            {
                "UserId": "123456789012"
            }
        ]
    }
}
```
For more information, see [Specifications for Amazon EC2 accelerated computing instances](https://docs.aws.amazon.com/ec2/latest/instancetypes/ac.html) in the *Amazon EC2 Instance Types Guide*.
+  For API details, see [ModifyFpgaImageAttribute](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-fpga-image-attribute.html) in *AWS CLI Command Reference*.
