---
title: "Amazon EC2 examples using AWS CLI: enable-image-block-public-access"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: enable-image-block-public-access."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-227.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-229.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: enable-image-block-public-access.

## enable-image-block-public-access

<a name="ec2_EnableImageBlockPublicAccess_cli_topic"></a>

The following code example shows how to use enable-image-block-public-access.

AWS CLI
To enable block public access for AMIs in the current Region
The following enable-image-block-public-access example enables block public access for AMIs at the account level in the current Region.

```
aws ec2 enable-image-block-public-access \
    --image-block-public-access-state {{block-new-sharing}}
```
Output:

```
{
    "ImageBlockPublicAccessState": "block-new-sharing"
}
```
For more information, see [Block public access to your AMIs](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/block-public-access-to-amis.html) in the *Amazon EC2 User Guide*.
+  For API details, see [EnableImageBlockPublicAccess](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/enable-image-block-public-access.html) in *AWS CLI Command Reference*.

## enable-image-deprecation

<a name="ec2_EnableImageDeprecation_cli_topic"></a>

The following code example shows how to use enable-image-deprecation.

AWS CLI
To deprecate an AMI
The following enable-image-deprecation example deprecates an AMI on a specific date and time. If you specify a value for seconds, Amazon EC2 rounds the seconds to the nearest minute. You must be the AMI owner to perform this procedure.

```
aws ec2 enable-image-deprecation \
    --image-id {{ami-1234567890abcdef0}} \
    --deprecate-at '{{2022-10-15T13:17:12.000Z}}'
```
Output:

```
{
    "Return": true
}
```
For more information, see [Deprecate an AMI](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ami-deprecate.html#deprecate-ami) in the *Amazon EC2 User Guide*.
+  For API details, see [EnableImageDeprecation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/enable-image-deprecation.html) in *AWS CLI Command Reference*.

## enable-image-deregistration-protection

<a name="ec2_EnableImageDeregistrationProtection_cli_topic"></a>

The following code example shows how to use enable-image-deregistration-protection.

AWS CLI
To enable deregistration protection
The following enable-image-deregistration-protection example enables deregistration protection for the specified image.

```
aws ec2 enable-image-deregistration-protection \
    --image-id {{ami-0b1a928a144a74ec9}}
```
Output:

```
{
    "Return": "enabled-without-cooldown"
}
```
For more information, see [Protect an EC2 AMI from deregistration](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ami-deregistration-protection.html) in the *Amazon EC2 User Guide*.
+  For API details, see [EnableImageDeregistrationProtection](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/enable-image-deregistration-protection.html) in *AWS CLI Command Reference*.

## enable-image

<a name="ec2_EnableImage_cli_topic"></a>

The following code example shows how to use enable-image.

AWS CLI
To enable an AMI
The following enable-image example enables the specified AMI.

```
aws ec2 enable-image \
    --image-id {{ami-1234567890abcdef0}}
```
Output:

```
{
    "Return": true
}
```
For more information, see [Disable an AMI](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/disable-an-ami.html) in the *Amazon EC2 User Guide*.
+  For API details, see [EnableImage](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/enable-image.html) in *AWS CLI Command Reference*.
