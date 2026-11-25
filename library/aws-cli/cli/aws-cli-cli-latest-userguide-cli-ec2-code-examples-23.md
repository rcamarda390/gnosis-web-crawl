---
title: "Amazon EC2 examples using AWS CLI: copy-image"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: copy-image."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-22.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-24.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: copy-image.

## copy-image

<a name="ec2_CopyImage_cli_topic"></a>

The following code example shows how to use copy-image.

AWS CLI
Example 1: To copy an AMI to another Region
The following copy-image example copies the specified AMI from the us-west-2 Region to the us-east-1 Region and adds a short description.

```
aws ec2 copy-image \
    --region {{us-east-1}} \
    --name {{ami-name}} \
    --source-region {{us-west-2}} \
    --source-image-id {{ami-0abcdef1234567890}} \
    --description {{"This is my copied image."}}
```
Output:

```
{
    "ImageId": "ami-0123456789abcdefg"
}
```
For more information, see [Copy an AMI](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/CopyingAMIs.html) in the *Amazon EC2 User Guide*.
Example 2: To copy an AMI to another Region and encrypt the backing snapshot
The following copy-image example copies the specified AMI from the us-west-2 Region to the current Region and encrypts the backing snapshot using the specified KMS key.

```
aws ec2 copy-image \
    --source-region {{us-west-2}} \
    --name {{ami-name}} \
    --source-image-id {{ami-0abcdef1234567890}} \
    --encrypted \
    --kms-key-id {{alias/my-kms-key}}
```
Output:

```
{
    "ImageId": "ami-0123456789abcdefg"
}
```
For more information, see [Copy an AMI](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/CopyingAMIs.html) in the *Amazon EC2 User Guide*.
Example 3: To include your user-defined AMI tags when copying an AMI
The following copy-image example uses the --copy-image-tags parameter to copy your user-defined AMI tags when copying the AMI.

```
aws ec2 copy-image \
    --region {{us-east-1}} \
    --name {{ami-name}} \
    --source-region {{us-west-2}} \
    --source-image-id {{ami-0abcdef1234567890}} \
    --description {{"This is my copied image."}} \
    --copy-image-tags
```
Output:

## copy-image (cont. 1)

```
{
    "ImageId": "ami-0123456789abcdefg"
}
```
For more information, see [Copy an AMI](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/CopyingAMIs.html) in the *Amazon EC2 User Guide*.
+  For API details, see [CopyImage](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/copy-image.html) in *AWS CLI Command Reference*.

## copy-snapshot

<a name="ec2_CopySnapshot_cli_topic"></a>

The following code example shows how to use copy-snapshot.

AWS CLI
Example 1: To copy a snapshot to another Region
The following copy-snapshot example copies the specified snapshot from the us-west-2 Region to the us-east-1 Region and adds a short description.

```
aws ec2 copy-snapshot \
    --region {{us-east-1}} \
    --source-region {{us-west-2}} \
    --source-snapshot-id {{snap-0abcdef1234567890}} \
    --description '{{This is my copied snapshot.}}'
```
Output:

```
{
    "SnapshotId": "snap-0abcdef1234567890"
}
```
Example 2: To copy an unencrypted snapshot and encrypt the new snapshot
The following copy-snapshot example copies the specified unencrypted snapshot from the us-west-2 Region to the current Region and encrypts the new snapshot using the specified KMS key.

```
aws ec2 copy-snapshot \
    --source-region {{us-west-2}} \
    --source-snapshot-id {{snap-0abcdef1234567890}} \
    --encrypted \
    --kms-key-id {{alias/my-kms-key}}
```
Output:

```
{
    "SnapshotId": "snap-0abcdef1234567890"
}
```
For more information, see [Copy an Amazon EBS snapshot](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-copy-snapshot.html) in the *Amazon EBS User Guide*.
+  For API details, see [CopySnapshot](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/copy-snapshot.html) in *AWS CLI Command Reference*.
