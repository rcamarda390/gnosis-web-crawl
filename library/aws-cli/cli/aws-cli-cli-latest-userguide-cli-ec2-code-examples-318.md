---
title: "Amazon EC2 examples using AWS CLI: run-instances (cont. 12)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: run-instances (cont. 12)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-317.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-319.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: run-instances (cont. 12).

## run-instances (cont. 12)

For more information about burstable performance instances, see [Burstable performance instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/burstable-performance-instances.html) in the *Amazon EC2 User Guide*.
+  For API details, see [RunInstances](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/run-instances.html) in *AWS CLI Command Reference*.

## run-scheduled-instances

<a name="ec2_RunScheduledInstances_cli_topic"></a>

The following code example shows how to use run-scheduled-instances.

AWS CLI
To launch a Scheduled Instance
The following run-scheduled-instances example launches the specified Scheduled Instance in a VPC.

```
aws ec2 run-scheduled-instances \
    --scheduled-instance-id {{sci-1234-1234-1234-1234-123456789012}} \
    --instance-count {{1}} \
    --launch-specification {{file://launch-specification.json}}
```
Contents of launch-specification.json:

```
{
    "ImageId": "ami-12345678",
    "KeyName": "my-key-pair",
    "InstanceType": "c4.large",
    "NetworkInterfaces": [
        {
            "DeviceIndex": 0,
            "SubnetId": "subnet-12345678",
            "AssociatePublicIpAddress": true,
            "Groups": [
                "sg-12345678"
            ]
        }
    ],
    "IamInstanceProfile": {
        "Name": "my-iam-role"
    }
}
```
Output:

```
{
    "InstanceIdSet": [
        "i-1234567890abcdef0"
    ]
}
```
For more information, see [Amazon EC2 billing and purchasing options](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-purchasing-options.html) in the *Amazon EC2 User Guide*.
The following run-scheduled-instances example launches the specified Scheduled Instance in EC2-Classic.

```
aws ec2 run-scheduled-instances \
    --scheduled-instance-id {{sci-1234-1234-1234-1234-123456789012}} \
    --instance-count {{1}} \
    --launch-specification {{file://launch-specification.json}}
```
Contents of launch-specification.json:

```
{
    "ImageId": "ami-12345678",
    "KeyName": "my-key-pair",
    "SecurityGroupIds": [
        "sg-12345678"
    ],
    "InstanceType": "c4.large",
    "Placement": {
        "AvailabilityZone": "us-west-2b"
    },
    "IamInstanceProfile": {
        "Name": "my-iam-role"
    }
}
```
Output:

## run-scheduled-instances (cont. 1)

```
{
    "InstanceIdSet": [
        "i-1234567890abcdef0"
    ]
}
```
For more information, see [Amazon EC2 billing and purchasing options](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-purchasing-options.html) in the *Amazon EC2 User Guide*.
+  For API details, see [RunScheduledInstances](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/run-scheduled-instances.html) in *AWS CLI Command Reference*.

## search-local-gateway-routes

<a name="ec2_SearchLocalGatewayRoutes_cli_topic"></a>

The following code example shows how to use search-local-gateway-routes.

AWS CLI
To search for routes in a local gateway route table
The following search-local-gateway-routes example searches for static routes in the specified local gateway route table.

```
aws ec2 search-local-gateway-routes \
    --local-gateway-route-table-id {{lgw-rtb-059615ef7dEXAMPLE}} \
    --filters {{"Name=type,Values=static"}}
```
Output:

```
{
    "Routes": [
        {
            "DestinationCidrBlock": "0.0.0.0/0",
            "LocalGatewayVirtualInterfaceGroupId": "lgw-vif-grp-07145b276bEXAMPLE",
            "Type": "static",
            "State": "deleted",
            "LocalGatewayRouteTableId": "lgw-rtb-059615ef7EXAMPLE"
        }
    ]
}
```
For more information, see [Local gateway route tables](https://docs.aws.amazon.com/outposts/latest/userguide/routing.html) in the *AWS Outposts User Guide*.
+  For API details, see [SearchLocalGatewayRoutes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/search-local-gateway-routes.html) in *AWS CLI Command Reference*.
