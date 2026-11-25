---
title: "Amazon EC2 examples using AWS CLI: assign-ipv6-addresses"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: assign-ipv6-addresses."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-7.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: assign-ipv6-addresses.

## assign-ipv6-addresses

<a name="ec2_AssignIpv6Addresses_cli_topic"></a>

The following code example shows how to use assign-ipv6-addresses.

AWS CLI
Example 1: To assign specific IPv6 addresses to a network interface
The following assign-ipv6-addresses example assigns the specified IPv6 addresses to the specified network interface.

```
aws ec2 assign-ipv6-addresses \
    --network-interface-id {{eni-38664473}} \
    --ipv6-addresses {{2001:db8:1234:1a00:3304:8879:34cf:4071}} {{2001:db8:1234:1a00:9691:9503:25ad:1761}}
```
Output:

```
{
    "AssignedIpv6Addresses": [
        "2001:db8:1234:1a00:3304:8879:34cf:4071",
        "2001:db8:1234:1a00:9691:9503:25ad:1761"
    ],
    "NetworkInterfaceId": "eni-38664473"
}
```
For more information, see [Manage the IPv6 addresses for your EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/working-with-ipv6-addresses.html) in the *Amazon EC2 User Guide*.
Example 2: To assign IPv6 addresses that Amazon selects to a network interface
The following assign-ipv6-addresses example assigns two IPv6 addresses to the specified network interface. Amazon automatically assigns these IPv6 addresses from the available IPv6 addresses in the IPv6 CIDR block range of the subnet.

```
aws ec2 assign-ipv6-addresses \
    --network-interface-id {{eni-38664473}} \
    --ipv6-address-count {{2}}
```
Output:

```
{
    "AssignedIpv6Addresses": [
        "2001:db8:1234:1a00:3304:8879:34cf:4071",
        "2001:db8:1234:1a00:9691:9503:25ad:1761"
    ],
    "NetworkInterfaceId": "eni-38664473"
}
```
For more information, see [Manage the IPv6 addresses for your EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/working-with-ipv6-addresses.html) in the *Amazon EC2 User Guide*.
+  For API details, see [AssignIpv6Addresses](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/assign-ipv6-addresses.html) in *AWS CLI Command Reference*.

## assign-private-ip-addresses

<a name="ec2_AssignPrivateIpAddresses_cli_topic"></a>

The following code example shows how to use assign-private-ip-addresses.

AWS CLI
Example 1: To assign a specific secondary private IP address to a network interface
The following assign-private-ip-addresses example assigns the specified secondary private IP address to the specified network interface.

```
aws ec2 assign-private-ip-addresses \
    --network-interface-id {{eni-e5aa89a3}} \
    --private-ip-addresses {{10.0.0.82}}
```
Output:

```
{
    "NetworkInterfaceId": "eni-e5aa89a3",
    "AssignedPrivateIpAddresses": [
        {
            "PrivateIpAddress": "10.0.0.82"
        }
    ]
}
```
For more information, see [Secondary IP addresses for your EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-secondary-ip-addresses.html) in the *Amazon EC2 User Guide*.
Example 2: To assign secondary private IP addresses that Amazon EC2 selects to a network interface
The following assign-private-ip-addresses example assigns two secondary private IP addresses to the specified network interface. Amazon EC2 automatically assigns these IP addresses from the available IP addresses in the CIDR block range of the subnet the network interface is associated with.

```
aws ec2 assign-private-ip-addresses \
    --network-interface-id {{eni-e5aa89a3}} \
    --secondary-private-ip-address-count {{2}}
```
Output:

## assign-private-ip-addresses (cont. 1)

```
{
    "NetworkInterfaceId": "eni-e5aa89a3",
    "AssignedPrivateIpAddresses": [
        {
            "PrivateIpAddress": "10.0.0.93"
        },
        {
            "PrivateIpAddress": "10.0.0.147"
        }
    ]
}
```
For more information, see [Secondary IP addresses for your EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-secondary-ip-addresses.html) in the *Amazon EC2 User Guide*.
+  For API details, see [AssignPrivateIpAddresses](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/assign-private-ip-addresses.html) in *AWS CLI Command Reference*.
