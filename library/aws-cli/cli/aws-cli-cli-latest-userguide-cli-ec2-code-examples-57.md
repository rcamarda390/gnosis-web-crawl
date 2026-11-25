---
title: "Amazon EC2 examples using AWS CLI: create-traffic-mirror-session"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: create-traffic-mirror-session."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-56.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-58.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: create-traffic-mirror-session.

## create-traffic-mirror-session

<a name="ec2_CreateTrafficMirrorSession_cli_topic"></a>

The following code example shows how to use create-traffic-mirror-session.

AWS CLI
To create a traffic mirror session
The following create-traffic-mirror-session example creates a traffic mirror session for the specified source and target for 25 bytes of the packet.

```
aws ec2 create-traffic-mirror-session \
    --description '{{example session}}' \
    --traffic-mirror-target-id {{tmt-07f75d8feeEXAMPLE}} \
    --network-interface-id {{eni-070203f901EXAMPLE}} \
    --session-number {{1}}  \
    --packet-length {{25}} \
    --traffic-mirror-filter-id {{tmf-04812ff784EXAMPLE}}
```
Output:

```
{
    "TrafficMirrorSession": {
        "TrafficMirrorSessionId": "tms-08a33b1214EXAMPLE",
        "TrafficMirrorTargetId": "tmt-07f75d8feeEXAMPLE",
        "TrafficMirrorFilterId": "tmf-04812ff784EXAMPLE",
        "NetworkInterfaceId": "eni-070203f901EXAMPLE",
        "OwnerId": "123456789012",
        "PacketLength": 25,
        "SessionNumber": 1,
        "VirtualNetworkId": 7159709,
        "Description": "example session",
        "Tags": []
    },
    "ClientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Create a traffic mirror session](https://docs.aws.amazon.com/vpc/latest/mirroring/create-traffic-mirroring-session.html) in the *Traffic Mirroring Guide*.
+  For API details, see [CreateTrafficMirrorSession](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-traffic-mirror-session.html) in *AWS CLI Command Reference*.

## create-traffic-mirror-target

<a name="ec2_CreateTrafficMirrorTarget_cli_topic"></a>

The following code example shows how to use create-traffic-mirror-target.

AWS CLI
Example 1: To create a Network Load Balancer traffic mirror target
The following create-traffic-mirror-target example creates a Network Load Balancer traffic mirror target.

```
aws ec2 create-traffic-mirror-target \
    --description '{{Example Network Load Balancer Target}}' \
    --network-load-balancer-arn {{arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/net/NLB/7cdec873EXAMPLE}}
```
Output:

```
{
    "TrafficMirrorTarget": {
        "Type": "network-load-balancer",
        "Tags": [],
        "Description": "Example Network Load Balancer Target",
        "OwnerId": "123456789012",
        "NetworkLoadBalancerArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/net/NLB/7cdec873EXAMPLE",
        "TrafficMirrorTargetId": "tmt-0dabe9b0a6EXAMPLE"
    },
    "ClientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
Example 2: To create a network traffic mirror target
The following create-traffic-mirror-target example creates a network interface Traffic Mirror target.

```
aws ec2 create-traffic-mirror-target \
    --description '{{Network interface target}}' \
    --network-interface-id {{eni-eni-01f6f631eEXAMPLE}}
```
Output:

## create-traffic-mirror-target (cont. 1)

```
{
    "ClientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "TrafficMirrorTarget": {
        "Description": "Network interface target",
        "NetworkInterfaceId": "eni-01f6f631eEXAMPLE",
        "TrafficMirrorTargetId": "tmt-02dcdbe2abEXAMPLE",
        "OwnerId": "123456789012",
        "Type": "network-interface",
        "Tags": []
    }
}
```
For more information, see [Create a traffic mirror target](https://docs.aws.amazon.com/vpc/latest/mirroring/create-traffic-mirroring-target.html) in the *Traffic Mirroring Guide*.
+  For API details, see [CreateTrafficMirrorTarget](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-traffic-mirror-target.html) in *AWS CLI Command Reference*.
