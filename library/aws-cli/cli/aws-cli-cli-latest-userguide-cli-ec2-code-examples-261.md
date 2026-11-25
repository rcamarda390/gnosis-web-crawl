---
title: "Amazon EC2 examples using AWS CLI: modify-identity-id-format"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: modify-identity-id-format."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-260.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-262.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: modify-identity-id-format.

## modify-identity-id-format

<a name="ec2_ModifyIdentityIdFormat_cli_topic"></a>

The following code example shows how to use modify-identity-id-format.

AWS CLI
Example 1: To enable an IAM role to use longer IDs for a resource
The following modify-identity-id-format example enables the IAM role EC2Role in your AWS account to use long ID format for the instance resource type.

```
aws ec2 modify-identity-id-format \
    --principal-arn {{arn:aws:iam::123456789012:role/EC2Role}} \
    --resource {{instance}} \
    --use-long-ids
```
This command produces no output.
For more information, see [Manage your Amazon EC2 resources](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/resources.html) in the *Amazon EC2 User Guide*.
Example 2: To enable an IAM user to use longer IDs for a resource
The following modify-identity-id-format example enables the IAM user AdminUser in your AWS account to use the longer ID format for the volume resource type.

```
aws ec2 modify-identity-id-format \
    --principal-arn {{arn:aws:iam::123456789012:user/AdminUser}} \
    --resource {{volume}} \
    --use-long-ids
```
This command produces no output.
The following modify-identity-id-format example enables the IAM user AdminUser in your AWS account to use the longer ID format for all supported resource types that are within their opt-in period.

```
aws ec2 modify-identity-id-format \
    --principal-arn {{arn:aws:iam::123456789012:user/AdminUser}} \
    --resource {{all-current}} \
    --use-long-ids
```
This command produces no output.
For more information, see [Manage your Amazon EC2 resources](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/resources.html) in the *Amazon EC2 User Guide*.
+  For API details, see [ModifyIdentityIdFormat](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-identity-id-format.html) in *AWS CLI Command Reference*.

## modify-image-attribute

<a name="ec2_ModifyImageAttribute_cli_topic"></a>

The following code example shows how to use modify-image-attribute.

AWS CLI
Example 1: To make an AMI public
The following modify-image-attribute example makes the specified AMI public.

```
aws ec2 modify-image-attribute \
    --image-id {{ami-5731123e}} \
    --launch-permission {{"Add=[{Group=all}]"}}
```
This command produces no output.
For more information, see [Make your AMI publicly available for use in Amazon EC2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/sharingamis-intro.html) in the *Amazon EC2 User Guide*.
Example 2: To make an AMI private
The following modify-image-attribute example makes the specified AMI private.

```
aws ec2 modify-image-attribute \
    --image-id {{ami-5731123e}} \
    --launch-permission {{"Remove=[{Group=all}]"}}
```
This command produces no output.
For more information, see [Make your AMI publicly available for use in Amazon EC2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/sharingamis-intro.html) in the *Amazon EC2 User Guide*.
Example 3: To grant launch permission to an AWS account
The following modify-image-attribute example grants launch permissions to the specified AWS account.

```
aws ec2 modify-image-attribute \
    --image-id {{ami-5731123e}} \
    --launch-permission {{"Add=[{UserId=123456789012}]"}}
```
This command produces no output.
For more information, see [Share an AMI with specific AWS accounts](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/sharingamis-explicit.html) in the *Amazon EC2 User Guide*.
Example 4: To remove launch permission from an AWS account
The following modify-image-attribute example removes launch permissions from the specified AWS account.

## modify-image-attribute (cont. 1)

```
aws ec2 modify-image-attribute \
    --image-id {{ami-5731123e}} \
    --launch-permission {{"Remove=[{UserId=123456789012}]"}}
```
This command produces no output.
For more information, see [Share an AMI with specific AWS accounts](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/sharingamis-explicit.html) in the *Amazon EC2 User Guide*.
+  For API details, see [ModifyImageAttribute](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-image-attribute.html) in *AWS CLI Command Reference*.
