---
title: "Amazon EC2 examples using AWS CLI: modify-volume (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: modify-volume (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-281.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-283.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: modify-volume (cont. 1).

## modify-volume (cont. 1)

```
{
    "VolumeModification": {
        "TargetSize": 350,
        "TargetVolumeType": "io1",
        "ModificationState": "modifying",
        "VolumeId": "vol-0721c1a9d08c93bf6",
        "TargetIops": 10000,
        "StartTime": "2019-05-17T11:38:57.000Z",
        "Progress": 0,
        "OriginalVolumeType": "gp2",
        "OriginalIops": 150,
        "OriginalSize": 50
    }
}
```
For more information, see [Request Amazon EBS volume modifications](https://docs.aws.amazon.com/ebs/latest/userguide/requesting-ebs-volume-modifications.html) in the *Amazon EBS User Guide*.
+  For API details, see [ModifyVolume](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-volume.html) in *AWS CLI Command Reference*.

## modify-vpc-attribute

<a name="ec2_ModifyVpcAttribute_cli_topic"></a>

The following code example shows how to use modify-vpc-attribute.

AWS CLI
Example 1: To modify the enableDnsSupport attribute
The following modify-vpc-attribute example modifies the enableDnsSupport attribute. This attribute indicates whether DNS resolution is enabled for the VPC. If this attribute is true, the Amazon DNS server resolves DNS hostnames for your instances to their corresponding IP addresses; otherwise, it does not.

```
aws ec2 modify-vpc-attribute \
    --vpc-id {{vpc-a01106c2}} \
    --enable-dns-support "{\"Value\":false}"
```
This command produces no output.
For more information, see [View and update DNS attributes for your VPC](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-dns-updating.html) in the *Amazon VPC User Guide*.
Example 2: To modify the enableDnsHostnames attribute
The following modify-vpc-attribute example modifies the enableDnsHostnames attribute. This attribute indicates whether instances launched in the VPC get DNS hostnames. If this attribute is true, instances in the VPC get DNS hostnames; otherwise, they do not.

```
aws ec2 modify-vpc-attribute \
    --vpc-id {{vpc-a01106c2}} \
    --enable-dns-hostnames "{\"Value\":false}"
```
This command produces no output.
For more information, see [View and update DNS attributes for your VPC](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-dns-updating.html) in the *Amazon VPC User Guide*.
+  For API details, see [ModifyVpcAttribute](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-vpc-attribute.html) in *AWS CLI Command Reference*.

## modify-vpc-endpoint-connection-notification

<a name="ec2_ModifyVpcEndpointConnectionNotification_cli_topic"></a>

The following code example shows how to use modify-vpc-endpoint-connection-notification.

AWS CLI
To modify an endpoint connection notification
The following modify-vpc-endpoint-connection-notification example changes the SNS topic for the specified endpoint connection notification.

```
aws ec2 modify-vpc-endpoint-connection-notification \
    --connection-notification-id {{vpce-nfn-008776de7e03f5abc}} \
    --connection-events {{Accept}} {{Reject}} \
    --connection-notification-arn {{arn:aws:sns:us-west-2:123456789012:mytopic}}
```
Output:

```
{
    "ReturnValue": true
}
```
For more information, see [Receive alerts for endpoint service events](https://docs.aws.amazon.com/vpc/latest/privatelink/create-notification-endpoint-service.html) in the *AWS PrivateLink User Guide*.
+  For API details, see [ModifyVpcEndpointConnectionNotification](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-vpc-endpoint-connection-notification.html) in *AWS CLI Command Reference*.
