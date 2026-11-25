---
title: "Amazon EC2 examples using AWS CLI: describe-traffic-mirror-sessions"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: describe-traffic-mirror-sessions."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-193.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-195.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: describe-traffic-mirror-sessions.

## describe-traffic-mirror-sessions

<a name="ec2_DescribeTrafficMirrorSessions_cli_topic"></a>

The following code example shows how to use describe-traffic-mirror-sessions.

AWS CLI
To describe a Traffic Mirror Session
The following describe-traffic-mirror-sessions example displays details of the your Traffic Mirror sessions.

```
aws ec2 describe-traffic-mirror-sessions
```
Output:

```
{
    "TrafficMirrorSessions": [
        {
            "Tags": [],
            "VirtualNetworkId": 42,
            "OwnerId": "123456789012",
            "Description": "TCP Session",
            "NetworkInterfaceId": "eni-0a471a5cf3EXAMPLE",
            "TrafficMirrorTargetId": "tmt-0dabe9b0a6EXAMPLE",
            "TrafficMirrorFilterId": "tmf-083e18f985EXAMPLE",
            "PacketLength": 20,
            "SessionNumber": 1,
            "TrafficMirrorSessionId": "tms-0567a4c684EXAMPLE"
        },
        {
            "Tags": [
                {
                    "Key": "Name",
                    "Value": "tag test"
                }
            ],
            "VirtualNetworkId": 13314501,
            "OwnerId": "123456789012",
            "Description": "TCP Session",
            "NetworkInterfaceId": "eni-0a471a5cf3EXAMPLE",
            "TrafficMirrorTargetId": "tmt-03665551cbEXAMPLE",
            "TrafficMirrorFilterId": "tmf-06c787846cEXAMPLE",
            "SessionNumber": 2,
            "TrafficMirrorSessionId": "tms-0060101cf8EXAMPLE"
        }
    ]
}
```
For more information, see [Create, modify, or delete a traffic mirror session](https://docs.aws.amazon.com/vpc/latest/mirroring/create-traffic-mirroring-session.html) in the *AWS Traffic Mirroring Guide*.
+  For API details, see [DescribeTrafficMirrorSessions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-traffic-mirror-sessions.html) in *AWS CLI Command Reference*.

## describe-traffic-mirror-targets

<a name="ec2_DescribeTrafficMirrorTargets_cli_topic"></a>

The following code example shows how to use describe-traffic-mirror-targets.

AWS CLI
To describe a traffic mirror target
The following describe-traffic-mirror-targets example displays information about the specified traffic mirror target.

```
aws ec2 describe-traffic-mirror-targets \
    --traffic-mirror-target-ids {{tmt-0dabe9b0a6EXAMPLE}}
```
Output:

```
{
    "TrafficMirrorTargets": [
        {
            "TrafficMirrorTargetId": "tmt-0dabe9b0a6EXAMPLE",
            "NetworkLoadBalancerArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/net/NLB/7cdec873fEXAMPLE",
            "Type": "network-load-balancer",
            "Description": "Example Network Load Balancer target",
            "OwnerId": "123456789012",
            "Tags": []
        }
    ]
}
```
For more information, see [View traffic mirror targets and modify target tags](https://docs.aws.amazon.com/vpc/latest/mirroring/modify-traffic-mirroring-targets.html) in the *Amazon VPC Traffic Mirroring Guide*.
+  For API details, see [DescribeTrafficMirrorTargets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-traffic-mirror-targets.html) in *AWS CLI Command Reference*.

## describe-transit-gateway-attachments

<a name="ec2_DescribeTransitGatewayAttachments_cli_topic"></a>

The following code example shows how to use describe-transit-gateway-attachments.

AWS CLI
To view your transit gateway attachments
The following describe-transit-gateway-attachments example displays details for your transit gateway attachments.

```
aws ec2 describe-transit-gateway-attachments
```
Output:
