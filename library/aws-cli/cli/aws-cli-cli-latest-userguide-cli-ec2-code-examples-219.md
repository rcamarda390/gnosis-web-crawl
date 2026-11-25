---
title: "Amazon EC2 examples using AWS CLI: disable-image-deprecation"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: disable-image-deprecation."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-218.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-220.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: disable-image-deprecation.

## disable-image-deprecation

<a name="ec2_DisableImageDeprecation_cli_topic"></a>

The following code example shows how to use disable-image-deprecation.

AWS CLI
To cancel the deprecation of an AMI
The following disable-image-deprecation example cancels the deprecation of an AMI, which removes the DeprecationTime field from the describe-images output. You must be the AMI owner to perform this procedure.

```
aws ec2 disable-image-deprecation \
    --image-id {{ami-1234567890abcdef0}}
```
Output:

```
{
    "Return": true
}
```
For more information, see [Deprecate an AMI](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ami-deprecate.html) in the *Amazon EC2 User Guide*.
+  For API details, see [DisableImageDeprecation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/disable-image-deprecation.html) in *AWS CLI Command Reference*.

## disable-image-deregistration-protection

<a name="ec2_DisableImageDeregistrationProtection_cli_topic"></a>

The following code example shows how to use disable-image-deregistration-protection.

AWS CLI
To disable deregistration protection
The following disable-image-deregistration-protection example disables deregistration protection for the specified image.

```
aws ec2 disable-image-deregistration-protection \
    --image-id {{ami-0b1a928a144a74ec9}}
```
Output:

```
{
    "Return": "disabled"
}
```
For more information, see [Protect an AMI from deregistration](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ami-deregistration-protection.html) in the *Amazon EC2 User Guide*.
+  For API details, see [DisableImageDeregistrationProtection](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/disable-image-deregistration-protection.html) in *AWS CLI Command Reference*.

## disable-image

<a name="ec2_DisableImage_cli_topic"></a>

The following code example shows how to use disable-image.

AWS CLI
To disable an AMI
The following disable-image example disables the specified AMI.

```
aws ec2 disable-image \
    --image-id {{ami-1234567890abcdef0}}
```
Output:

```
{
    "Return": true
}
```
For more information, see [Disable an AMI](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/disable-an-ami.html) in the *Amazon EC2 User Guide*.
+  For API details, see [DisableImage](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/disable-image.html) in *AWS CLI Command Reference*.

## disable-ipam-organization-admin-account

<a name="ec2_DisableIpamOrganizationAdminAccount_cli_topic"></a>

The following code example shows how to use disable-ipam-organization-admin-account.

AWS CLI
To disable the delegated IPAM admin
The following disable-ipam-organization-admin-account example disables the delegated IPAM admin in your AWS account.
In certain scenarios, you'll integrate IPAM with AWS Organizations. When you do that, the AWS Organizations management account delegates an AWS Organizations member account as the IPAM admin.
In this example, you are the AWS Organizations management account that delegated the IPAM admin account and you want to disable that account from being the IPAM admin.
You can use any AWS Region when making this request. You don't have to use the Region where you originally delegated the admin, where the IPAM was created, or an IPAM operating Region. If you disable the delegated admin account, you can re-enable it at any time or delegate a new account as IPAM admin.
aws ec2 disable-ipam-organization-admin-account --delegated-admin-account-id 123456789012
Output:

```
{
    "Success": true
}
```
For more information, see [Integrate IPAM with accounts in an AWS Organization](https://docs.aws.amazon.com/vpc/latest/ipam/enable-integ-ipam.html) in the *Amazon VPC IPAM User Guide*.
+  For API details, see [DisableIpamOrganizationAdminAccount](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/disable-ipam-organization-admin-account.html) in *AWS CLI Command Reference*.
