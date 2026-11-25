---
title: "Amazon EC2 examples using AWS CLI: describe-identity-id-format"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: describe-identity-id-format."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-121.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-123.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: describe-identity-id-format.

## describe-identity-id-format

<a name="ec2_DescribeIdentityIdFormat_cli_topic"></a>

The following code example shows how to use describe-identity-id-format.

AWS CLI
Example 1: To describe the ID format for an IAM role
The following describe-identity-id-format example describes the ID format received by instances created by the IAM role EC2Role in your AWS account.

```
aws ec2 describe-identity-id-format \
    --principal-arn {{arn:aws:iam::123456789012:role/my-iam-role}} \
    --resource {{instance}}
```
The following output indicates that instances created by this role receive IDs in long ID format.
Output:

```
{
    "Statuses": [
        {
            "Deadline": "2016-12-15T00:00:00Z",
            "Resource": "instance",
            "UseLongIds": true
        }
    ]
}
```
For more information, see [Manage your Amazon EC2 resources](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/resources.html) in the *Amazon EC2 User Guide*.
Example 2: To describe the ID format for an IAM user
The following describe-identity-id-format example describes the ID format received by snapshots created by the IAM user AdminUser in your AWS account.

```
aws ec2 describe-identity-id-format \
    --principal-arn {{arn:aws:iam::123456789012:user/AdminUser}} \
    --resource {{snapshot}}
```
The output indicates that snapshots created by this user receive IDs in long ID format.
Output:

```
{
    "Statuses": [
        {
            "Deadline": "2016-12-15T00:00:00Z",
            "Resource": "snapshot",
            "UseLongIds": true
        }
    ]
}
```
For more information, see [Manage your Amazon EC2 resources](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/resources.html) in the *Amazon EC2 User Guide*.
+  For API details, see [DescribeIdentityIdFormat](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-identity-id-format.html) in *AWS CLI Command Reference*.

## describe-image-attribute

<a name="ec2_DescribeImageAttribute_cli_topic"></a>

The following code example shows how to use describe-image-attribute.

AWS CLI
Example 1: To describe the launch permissions for an AMI
The following describe-image-attribute example describes the launch permissions for the specified AMI.

```
aws ec2 describe-image-attribute \
    --image-id {{ami-5731123e}} \
    --attribute {{launchPermission}}
```
Output:

```
{
    "LaunchPermissions": [
        {
            "UserId": "123456789012"
        }
    ],
    "ImageId": "ami-5731123e"
}
```
For more information, see [Share an AMI with specific AWS accounts](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/sharingamis-explicit.html) in the *Amazon EC2 User Guide*.
Example 2: To describe the product codes for an AMI
The following describe-image-attribute example describes the product codes for the specified AMI. Note that this AMI has no product codes.

```
aws ec2 describe-image-attribute \
    --image-id {{ami-5731123e}} \
    --attribute {{productCodes}}
```
Output:

```
{
    "ProductCodes": [],
    "ImageId": "ami-5731123e"
}
```
For more information, see [Paid AMIs in the AWS Marketplace for Amazon EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/paid-amis.html) in the *Amazon EC2 User Guide*.
+  For API details, see [DescribeImageAttribute](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-image-attribute.html) in *AWS CLI Command Reference*.
