---
title: "Amazon EC2 examples using AWS CLI: terminate-instances"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: terminate-instances."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-321.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-323.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: terminate-instances.

## terminate-instances

<a name="ec2_TerminateInstances_cli_topic"></a>

The following code example shows how to use terminate-instances.

AWS CLI
To terminate an Amazon EC2 instance
The following terminate-instances example terminates the specified instance.

```
aws ec2 terminate-instances \
    --instance-ids {{i-1234567890abcdef0}}
```
Output:

```
{
    "TerminatingInstances": [
        {
            "InstanceId": "i-1234567890abcdef0",
            "CurrentState": {
                "Code": 32,
                "Name": "shutting-down"
            },
            "PreviousState": {
                "Code": 16,
                "Name": "running"
            }
        }
    ]
}
```
For more information, see [Launching, listing, and deleting Amazon EC2 instances in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-ec2-instances.md) in the *AWS Command Line Interface User Guide*.
+  For API details, see [TerminateInstances](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/terminate-instances.html) in *AWS CLI Command Reference*.

## unassign-ipv6-addresses

<a name="ec2_UnassignIpv6Addresses_cli_topic"></a>

The following code example shows how to use unassign-ipv6-addresses.

AWS CLI
To unassign an IPv6 address from a network interface
The following unassign-ipv6-addresses example unassigns the specified IPv6 address from the specified network interface.

```
aws ec2 unassign-ipv6-addresses \
    --ipv6-addresses {{2001:db8:1234:1a00:3304:8879:34cf:4071}} \
    --network-interface-id {{eni-23c49b68}}
```
Output:

```
{
    "NetworkInterfaceId": "eni-23c49b68",
    "UnassignedIpv6Addresses": [
        "2001:db8:1234:1a00:3304:8879:34cf:4071"
    ]
}
```
For more information, see [Manage the IPv6 addresses for your EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/working-with-ipv6-addresses.html) in the *Amazon EC2 User Guide*.
+  For API details, see [UnassignIpv6Addresses](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/unassign-ipv6-addresses.html) in *AWS CLI Command Reference*.

## unassign-private-ip-addresses

<a name="ec2_UnassignPrivateIpAddresses_cli_topic"></a>

The following code example shows how to use unassign-private-ip-addresses.

AWS CLI
To unassign a secondary private IP address from a network interface
The following unassign-private-ip-addresses example unassigns the specified private IP address from the specified network interface.

```
aws ec2 unassign-private-ip-addresses \
    --network-interface-id {{eni-e5aa89a3}} \
    --private-ip-addresses {{10.0.0.82}}
```
This command produces no output.
For more information, see [Secondary IP addresses for your EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-secondary-ip-addresses.html) in the *Amazon EC2 User Guide*.
+  For API details, see [UnassignPrivateIpAddresses](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/unassign-private-ip-addresses.html) in *AWS CLI Command Reference*.
