---
title: "Amazon EC2 examples using AWS CLI: describe-flow-logs (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: describe-flow-logs (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-117.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-119.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: describe-flow-logs (cont. 2).

## describe-flow-logs (cont. 2)

```
{
    "FlowLogs": [
        {
            "CreationTime": "2021-06-10T08:15:42.317Z",
            "DeliverLogsPermissionArn": "arn:aws:iam::123456789012:role/flow-logs-role",
            "DeliverLogsStatus": "SUCCESS",
            "FlowLogId": "fl-1a2b3c4d5e6f7a8b9",
            "MaxAggregationInterval": 600,
            "FlowLogStatus": "ACTIVE",
            "LogGroupName": "MyFlowLogs",
            "ResourceId": "vpc-1a2b3c4d5e6f7a8b9",
            "TrafficType": "ALL",
            "LogDestinationType": "cloud-watch-logs",
            "LogFormat": "${version} ${account-id} ${interface-id} ${srcaddr} ${dstaddr} ${srcport} ${dstport} ${protocol} ${packets} ${bytes} ${start} ${end} ${action} ${log-status}"
        }
    ]
}
```
For more information, see [Work with flow logs](https://docs.aws.amazon.com/vpc/latest/userguide/working-with-flow-logs.html) in the *Amazon VPC User Guide*.
+  For API details, see [DescribeFlowLogs](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-flow-logs.html) in *AWS CLI Command Reference*.

## describe-fpga-image-attribute

<a name="ec2_DescribeFpgaImageAttribute_cli_topic"></a>

The following code example shows how to use describe-fpga-image-attribute.

AWS CLI
To describe the attributes of an Amazon FPGA image
The following describe-fpga-image-attribute example describes the load permissions for the specified AFI.

```
aws ec2 describe-fpga-image-attribute \
    --fpga-image-id {{afi-0d123e123bfc85abc}} \
    --attribute {{loadPermission}}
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
+  For API details, see [DescribeFpgaImageAttribute](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-fpga-image-attribute.html) in *AWS CLI Command Reference*.

## describe-fpga-images

<a name="ec2_DescribeFpgaImages_cli_topic"></a>

The following code example shows how to use describe-fpga-images.

AWS CLI
To describe Amazon FPGA images
The following describe-fpga-images example describes AFIs that are owned by account 123456789012.

```
aws ec2 describe-fpga-images \
    --filters {{Name=owner-id,Values=123456789012}}
```
Output:

```
{
    "FpgaImages": [
        {
            "UpdateTime": "2017-12-22T12:09:14.000Z",
            "Name": "my-afi",
            "PciId": {
                "SubsystemVendorId": "0xfedd",
                "VendorId": "0x1d0f",
                "DeviceId": "0xf000",
                "SubsystemId": "0x1d51"
            },
            "FpgaImageGlobalId": "agfi-123cb27b5e84a0abc",
            "Public": false,
            "State": {
                "Code": "available"
            },
            "ShellVersion": "0x071417d3",
            "OwnerId": "123456789012",
            "FpgaImageId": "afi-0d123e123bfc85abc",
            "CreateTime": "2017-12-22T11:43:33.000Z",
            "Description": "my-afi"
        }
    ]
}
```
For more information, see [Specifications for Amazon EC2 accelerated computing instances](https://docs.aws.amazon.com/ec2/latest/instancetypes/ac.html) in the *Amazon EC2 Instance Types Guide*.
+  For API details, see [DescribeFpgaImages](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-fpga-images.html) in *AWS CLI Command Reference*.

## describe-host-reservation-offerings

<a name="ec2_DescribeHostReservationOfferings_cli_topic"></a>

The following code example shows how to use describe-host-reservation-offerings.

AWS CLI
To describe Dedicated Host Reservation offerings
The following describe-host-reservation-offerings example describes the Dedicated Host Reservations for the M4 instance family that are available to purchase.

```
aws ec2 describe-host-reservation-offerings \
    --filter {{Name=instance-family,Values=m4}}
```
Output:
