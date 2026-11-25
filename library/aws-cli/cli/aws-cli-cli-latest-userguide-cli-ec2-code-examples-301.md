---
title: "Amazon EC2 examples using AWS CLI: reset-address-attribute"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: reset-address-attribute."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-300.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-302.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: reset-address-attribute.

## reset-address-attribute

<a name="ec2_ResetAddressAttribute_cli_topic"></a>

The following code example shows how to use reset-address-attribute.

AWS CLI
To reset the domain name attribute associated with an elastic IP address
The following reset-address-attribute examples reset the domain name attribute of an elastic IP address.
For Linux, use the following command.

```
aws ec2 reset-address-attribute \
    --allocation-id {{eipalloc-abcdef01234567890}} \
    --attribute {{domain-name}}
```
For Windows, use the following command.

```
aws ec2 reset-address-attribute {{^}}
    --allocation-id {{eipalloc-abcdef01234567890}} {{^}}
    --attribute {{domain-name}}
```
Output:

```
{
    "Address": {
        "PublicIp": "192.0.2.0",
        "AllocationId": "eipalloc-abcdef01234567890",
        "PtrRecord": "example.com.",
        "PtrRecordUpdate": {
            "Value": "example.net.",
            "Status": "PENDING"
        }
    }
}
```
To monitor the pending change, see [describe-addresses-attribute](https://docs.aws.amazon.com/cli/latest/reference/ec2/describe-addresses-attribute.html) in the *AWS CLI Command Reference*.
For more information, see [Create a reverse DNS record for email on Amazon EC2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_Elastic_Addressing_Reverse_DNS.html) in the *Amazon EC2 User Guide*.
+  For API details, see [ResetAddressAttribute](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/reset-address-attribute.html) in *AWS CLI Command Reference*.

## reset-ebs-default-kms-key-id

<a name="ec2_ResetEbsDefaultKmsKeyId_cli_topic"></a>

The following code example shows how to use reset-ebs-default-kms-key-id.

AWS CLI
To reset your default CMK for EBS encryption
The following reset-ebs-default-kms-key-id example resets the default CMK for EBS encryption for your AWS account in the current Region.

```
aws ec2 reset-ebs-default-kms-key-id
```
Output:

```
{
    "KmsKeyId": "arn:aws:kms:us-west-2:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Enable Amazon EBS encryption by default](https://docs.aws.amazon.com/ebs/latest/userguide/encryption-by-default.html) in the *Amazon EBS User Guide*.
+  For API details, see [ResetEbsDefaultKmsKeyId](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/reset-ebs-default-kms-key-id.html) in *AWS CLI Command Reference*.

## reset-fpga-image-attribute

<a name="ec2_ResetFpgaImageAttribute_cli_topic"></a>

The following code example shows how to use reset-fpga-image-attribute.

AWS CLI
To reset the attributes of an Amazon FPGA image
The following reset-fpga-image-attribute example resets the load permissions for the specified AFI.

```
aws ec2 reset-fpga-image-attribute \
    --fpga-image-id {{afi-0d123e123bfc85abc}} \
    --attribute {{loadPermission}}
```
Output:

```
{
    "Return": true
}
```
For more information, see [Specifications for Amazon EC2 accelerated computing instances](https://docs.aws.amazon.com/ec2/latest/instancetypes/ac.html) in the *Amazon EC2 Instance Types Guide*.
+  For API details, see [ResetFpgaImageAttribute](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/reset-fpga-image-attribute.html) in *AWS CLI Command Reference*.

## reset-image-attribute

<a name="ec2_ResetImageAttribute_cli_topic"></a>

The following code example shows how to use reset-image-attribute.

AWS CLI
To reset the launchPermission attribute
The following reset-image-attribute example resets the launchPermission attribute for the specified AMI to its default value. By default, AMIs are private.

```
aws ec2 reset-image-attribute \
    --image-id {{ami-5731123e}} \
    --attribute {{launchPermission}}
```
This command produces no output.
For more information, see [Share an AMI with specific AWS accounts](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/sharingamis-explicit.html) in the *Amazon EC2 User Guide*.
+  For API details, see [ResetImageAttribute](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/reset-image-attribute.html) in *AWS CLI Command Reference*.
