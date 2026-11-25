---
title: "Amazon EC2 examples using AWS CLI: create-volume (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: create-volume (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-66.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-68.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: create-volume (cont. 2).

## create-volume (cont. 2)

```
aws ec2 create-volume \
    --volume-type {{gp2}} \
    --size {{80}} \
    --encrypted \
    --kms-key-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --availability-zone {{us-west-2a}}
```
For more information, see [Amazon EBS encryption](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-encryption.html) in the *Amazon EBS User Guide*.
Example 4: To create a volume with tags
The following create-volume example creates a volume and adds two tags.

```
aws ec2 create-volume \
    --availability-zone {{us-west-2a}} \
    --volume-type {{gp2}} \
    --size {{80}} \
    --tag-specifications '{{ResourceType=volume,Tags=[{Key=purpose,Value=production},{Key=cost-center,Value=cc123}]}}'
```
Output:

```
{
    "AvailabilityZoneId": "use1-az1",
    "AvailabilityZone": "us-west-2a",
    "Tags": [
        {
            "Key": "purpose",
            "Value": "production"
        },
        {
            "Key": "cost-center",
            "Value": "cc123"
        }
    ],
    "Encrypted": false,
    "VolumeType": "gp2",
    "VolumeId": "vol-1234567890abcdef0",
    "State": "creating",
    "Iops": 240,
    "SnapshotId": "",
    "CreateTime": "2025-03-12T19:21:34.000Z",
    "Size": 80
}
```
For more information, see [Create an Amazon EBS volume](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-creating-volume.html) in the *Amazon EBS User Guide*.
+  For API details, see [CreateVolume](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-volume.html) in *AWS CLI Command Reference*.

## create-vpc-endpoint-connection-notification

<a name="ec2_CreateVpcEndpointConnectionNotification_cli_topic"></a>

The following code example shows how to use create-vpc-endpoint-connection-notification.

AWS CLI
To create an endpoint connection notification
The following create-vpc-endpoint-connection-notification example creates a notification for a specific endpoint service that alerts you when interface endpoints have connected to your service and when endpoints have been accepted for your service.

```
aws ec2 create-vpc-endpoint-connection-notification \
    --connection-notification-arn {{arn:aws:sns:us-west-2:123456789012:VpceNotification}} \
    --connection-events {{Connect}} {{Accept}} \
    --service-id {{vpce-svc-1237881c0d25a3abc}}
```
Output:

```
{
    "ConnectionNotification": {
        "ConnectionNotificationState": "Enabled",
        "ConnectionNotificationType": "Topic",
        "ServiceId": "vpce-svc-1237881c0d25a3abc",
        "ConnectionEvents": [
            "Accept",
            "Connect"
        ],
        "ConnectionNotificationId": "vpce-nfn-008776de7e03f5abc",
        "ConnectionNotificationArn": "arn:aws:sns:us-west-2:123456789012:VpceNotification"
    }
}
```
For more information, see [Receive alerts for endpoint service events](https://docs.aws.amazon.com/vpc/latest/privatelink/create-notification-endpoint-service.html) in the *AWS PrivateLink User Guide*.
+  For API details, see [CreateVpcEndpointConnectionNotification](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-vpc-endpoint-connection-notification.html) in *AWS CLI Command Reference*.
