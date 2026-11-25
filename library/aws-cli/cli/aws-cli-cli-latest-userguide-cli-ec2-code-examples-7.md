---
title: "Amazon EC2 examples using AWS CLI: assign-private-nat-gateway-address"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: assign-private-nat-gateway-address."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-8.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: assign-private-nat-gateway-address.

## assign-private-nat-gateway-address

<a name="ec2_AssignPrivateNatGatewayAddress_cli_topic"></a>

The following code example shows how to use assign-private-nat-gateway-address.

AWS CLI
To assign private IP addresses to your private NAT gateway
The following assign-private-nat-gateway-address example assigns two private IP addresses to the specified private NAT gateway.

```
aws ec2 assign-private-nat-gateway-address \
    --nat-gateway-id {{nat-1234567890abcdef0}} \
    --private-ip-address-count {{2}}
```
Output:

```
{
    "NatGatewayId": "nat-1234567890abcdef0",
    "NatGatewayAddresses": [
        {
            "NetworkInterfaceId": "eni-0065a61b324d1897a",
            "IsPrimary": false,
            "Status": "assigning"
        },
        {
            "NetworkInterfaceId": "eni-0065a61b324d1897a",
            "IsPrimary": false,
            "Status": "assigning"
        }
    ]
}
```
For more information, see [NAT gateways](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-nat-gateway.html) in the *Amazon VPC User Guide*.
+  For API details, see [AssignPrivateNatGatewayAddress](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/assign-private-nat-gateway-address.html) in *AWS CLI Command Reference*.

## associate-address

<a name="ec2_AssociateAddress_cli_topic"></a>

The following code example shows how to use associate-address.

AWS CLI
Example 1: To associate an Elastic IP address with an instance
The following associate-address example associates an Elastic IP address with the specified EC2 instance.

```
aws ec2 associate-address \
    --instance-id {{i-0b263919b6498b123}} \
    --allocation-id {{eipalloc-64d5890a}}
```
Output:

```
{
    "AssociationId": "eipassoc-2bebb745"
}
```
Example 2: To associate an Elastic IP address with a network interface
The following associate-address example associates the specified Elastic IP address with the specified network interface.

```
aws ec2 associate-address \
    --allocation-id {{eipalloc-64d5890a}} \
    --network-interface-id {{eni-1a2b3c4d}}
```
Output:

```
{
    "AssociationId": "eipassoc-2bebb745"
}
```
Example 3: To associate an Elastic IP address with a private IP address
The following associate-address example associates the specified Elastic IP address with the specified private IP address in the specified network interface.

```
aws ec2 associate-address \
    --allocation-id {{eipalloc-64d5890a}} \
    --network-interface-id {{eni-1a2b3c4d}} \
    --private-ip-address {{10.0.0.85}}
```
Output:

```
{
    "AssociationId": "eipassoc-2bebb745"
}
```
For more information, see [Elastic IP addresses](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/elastic-ip-addresses-eip.html) in the *Amazon EC2 User Guide*.
+  For API details, see [AssociateAddress](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/associate-address.html) in *AWS CLI Command Reference*.

## associate-client-vpn-target-network

<a name="ec2_AssociateClientVpnTargetNetwork_cli_topic"></a>

The following code example shows how to use associate-client-vpn-target-network.

AWS CLI
To associate a target network with a Client VPN endpoint
The following associate-client-vpn-target-network example associates a subnet with the specified Client VPN endpoint.

```
aws ec2 associate-client-vpn-target-network \
    --subnet-id {{subnet-0123456789abcabca}} \
    --client-vpn-endpoint-id {{cvpn-endpoint-123456789012abcde}}
```
Output:

```
{
    "AssociationId": "cvpn-assoc-12312312312312312",
    "Status": {
        "Code": "associating"
    }
}
```
For more information, see [Target Networks](https://docs.aws.amazon.com/vpn/latest/clientvpn-admin/cvpn-working-target.html) in the *AWS Client VPN Administrator Guide*.
+  For API details, see [AssociateClientVpnTargetNetwork](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/associate-client-vpn-target-network.html) in *AWS CLI Command Reference*.
