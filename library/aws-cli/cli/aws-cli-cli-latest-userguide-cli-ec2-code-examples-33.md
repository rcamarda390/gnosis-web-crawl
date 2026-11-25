---
title: "Amazon EC2 examples using AWS CLI: create-instance-connect-endpoint"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: create-instance-connect-endpoint."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-32.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-34.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: create-instance-connect-endpoint.

## create-instance-connect-endpoint

<a name="ec2_CreateInstanceConnectEndpoint_cli_topic"></a>

The following code example shows how to use create-instance-connect-endpoint.

AWS CLI
To create an EC2 Instance Connect Endpoint
The following create-instance-connect-endpoint example creates an EC2 Instance Connect Endpoint in the specified subnet.

```
aws ec2 create-instance-connect-endpoint \
    --subnet-id {{subnet-0123456789example}}
```
Output:

```
{
    "InstanceConnectEndpoint": {
        "VpcId": "vpc-0123abcd",
        "InstanceConnectEndpointArn": "arn:aws:ec2:us-west-2:123456789012:instance-connect-endpoint/eice-0123456789example",
        "AvailabilityZone": "us-west-2a",
        "NetworkInterfaceIds": [
            "eni-0123abcd"
        ],
        "PreserveClientIp": true,
        "Tags": [],
        "FipsDnsName": "eice-0123456789example.0123abcd.fips.ec2-instance-connect-endpoint.us-west-2.amazonaws.com",
        "StateMessage": "",
        "State": "create-complete",
        "DnsName": "eice-0123456789example.0123abcd.ec2-instance-connect-endpoint.us-west-2.amazonaws.com",
        "SubnetId": "subnet-0123abcd",
        "OwnerId": "123456789012",
        "SecurityGroupIds": [
            "sg-0123abcd"
        ],
        "InstanceConnectEndpointId": "eice-0123456789example",
        "CreatedAt": "2023-04-07T15:43:53.000Z"
    }
}
```
For more information, see [Create an EC2 Instance Connect Endpoint](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/create-ec2-instance-connect-endpoints.html) in the *Amazon EC2 User Guide*.
+  For API details, see [CreateInstanceConnectEndpoint](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-instance-connect-endpoint.html) in *AWS CLI Command Reference*.

## create-instance-event-window

<a name="ec2_CreateInstanceEventWindow_cli_topic"></a>

The following code example shows how to use create-instance-event-window.

AWS CLI
Example 1: To create an event window with a time range
The following create-instance-event-window example creates an event window with a time range. You can't also specify the cron-expression parameter.

```
aws ec2 create-instance-event-window \
    --time-ranges {{StartWeekDay=monday,StartHour=2,EndWeekDay=wednesday,EndHour=8}} \
    --tag-specifications {{"ResourceType=instance-event-window,Tags=[{Key=K1,Value=V1}]"}} \
    --name {{myEventWindowName}}
```
Output:

```
{
    "InstanceEventWindow": {
        "InstanceEventWindowId": "iew-0abcdef1234567890",
        "TimeRanges": [
            {
                "StartWeekDay": "monday",
                "StartHour": 2,
                "EndWeekDay": "wednesday",
                "EndHour": 8
            }
        ],
        "Name": "myEventWindowName",
        "State": "creating",
        "Tags": [
            {
                "Key": "K1",
                "Value": "V1"
            }
        ]
    }
}
```
For event window constraints, see [Considerations](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/event-windows.html#event-windows-considerations) in the *Amazon EC2 User Guide*.
Example 2: To create an event window with a cron expression
The following create-instance-event-window example creates an event window with a cron expression. You can't also specify the time-range parameter.

```
aws ec2 create-instance-event-window \
    --cron-expression {{"* 21-23 * * 2,3"}} \
    --tag-specifications {{"ResourceType=instance-event-window,Tags=[{Key=K1,Value=V1}]"}} \
    --name {{myEventWindowName}}
```
Output:
