---
title: "Amazon EC2 examples using AWS CLI: create-vpn-connection"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: create-vpn-connection."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-73.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-75.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: create-vpn-connection.

## create-vpn-connection

<a name="ec2_CreateVpnConnection_cli_topic"></a>

The following code example shows how to use create-vpn-connection.

AWS CLI
Example 1: To create a VPN connection with dynamic routing
The following create-vpn-connection example creates a VPN connection between the specified virtual private gateway and the specified customer gateway, and applies tags to the VPN connection. The output includes the configuration information for your customer gateway device, in XML format.

```
aws ec2 create-vpn-connection \
    --type {{ipsec.1}} \
    --customer-gateway-id {{cgw-0abc1234def567890}} \
    --vpn-gateway-id {{vgw-1a1a1a1a1a1a2b2b2}} \
    --tag-specifications '{{ResourceType=vpn-connection,Tags=[{Key=Name,Value=BGP-VPN}]}}'
```
Output:

## create-vpn-connection (cont. 1)

```
{
    "VpnConnection": {
        "CustomerGatewayConfiguration": "...configuration information...",
        "CustomerGatewayId": "cgw-0abc1234def567890",
        "Category": "VPN",
        "State": "pending",
        "VpnConnectionId": "vpn-1a2b3c4d5e6f7a8b9",
        "VpnGatewayId": "vgw-1a1a1a1a1a1a2b2b2",
        "Options": {
            "EnableAcceleration": false,
            "StaticRoutesOnly": false,
            "LocalIpv4NetworkCidr": "0.0.0.0/0",
            "RemoteIpv4NetworkCidr": "0.0.0.0/0",
            "TunnelInsideIpVersion": "ipv4",
            "TunnelOptions": [
                {},
                {}
            ]
        },
        "Routes": [],
        "Tags": [
            {
                "Key": "Name",
                "Value": "BGP-VPN"
            }
        ]
    }
}
```
For more information, see [How AWS Site-to-Site VPN works](https://docs.aws.amazon.com/vpn/latest/s2svpn/how_it_works.html) in the *AWS Site-to-Site VPN User Guide*.
Example 2: To create a VPN connection with static routing
The following create-vpn-connection example creates a VPN connection between the specified virtual private gateway and the specified customer gateway. The options specify static routing. The output includes the configuration information for your customer gateway device, in XML format.

```
aws ec2 create-vpn-connection \
    --type {{ipsec.1}} \
    --customer-gateway-id {{cgw-0abc1234def567890}} \
    --vpn-gateway-id {{vgw-1a1a1a1a1a1a2b2b2}} \
    --options "{\"StaticRoutesOnly\":true}"
```
Output:

## create-vpn-connection (cont. 2)

```
{
    "VpnConnection": {
        "CustomerGatewayConfiguration": "..configuration information...",
        "CustomerGatewayId": "cgw-0abc1234def567890",
        "Category": "VPN",
        "State": "pending",
        "VpnConnectionId": "vpn-1a2b3c4d5e6f7a8b9",
        "VpnGatewayId": "vgw-1a1a1a1a1a1a2b2b2",
        "Options": {
            "EnableAcceleration": false,
            "StaticRoutesOnly": true,
            "LocalIpv4NetworkCidr": "0.0.0.0/0",
            "RemoteIpv4NetworkCidr": "0.0.0.0/0",
            "TunnelInsideIpVersion": "ipv4",
            "TunnelOptions": [
                {},
                {}
            ]
        },
        "Routes": [],
        "Tags": []
    }
}
```
For more information, see [How AWS Site-to-Site VPN works](https://docs.aws.amazon.com/vpn/latest/s2svpn/how_it_works.html) in the *AWS Site-to-Site VPN User Guide*.
Example 3: To create a VPN connection and specify your own inside CIDR and pre-shared key
The following create-vpn-connection example creates a VPN connection and specifies the inside IP address CIDR block and a custom pre-shared key for each tunnel. The specified values are returned in the CustomerGatewayConfiguration information.

```
aws ec2 create-vpn-connection \
    --type {{ipsec.1}} \
    --customer-gateway-id {{cgw-0abc1234def567890}} \
    --vpn-gateway-id {{vgw-1a1a1a1a1a1a2b2b2}} \
    --options TunnelOptions='[{TunnelInsideCidr=169.254.12.0/30,PreSharedKey=ExamplePreSharedKey1},{TunnelInsideCidr=169.254.13.0/30,PreSharedKey=ExamplePreSharedKey2}]'
```
Output:
