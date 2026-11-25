---
title: "Amazon EC2 examples using AWS CLI: modify-vpc-peering-connection-options (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: modify-vpc-peering-connection-options (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-284.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-286.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: modify-vpc-peering-connection-options (cont. 1).

## modify-vpc-peering-connection-options (cont. 1)

```
aws ec2 modify-vpc-peering-connection-options \
    --vpc-peering-connection-id {{pcx-aaaabbbb}} \
    --requester-peering-connection-options {{AllowDnsResolutionFromRemoteVpc=true}}
```
Output:

```
{
    "RequesterPeeringConnectionOptions": {
        "AllowDnsResolutionFromRemoteVpc": true
    }
}
```
For more information, see [Enable DNS resolution for a VPC peering connection](https://docs.aws.amazon.com/vpc/latest/peering/vpc-peering-dns.html) in the *Amazon VPC Peering Guide*.
+  For API details, see [ModifyVpcPeeringConnectionOptions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-vpc-peering-connection-options.html) in *AWS CLI Command Reference*.

## modify-vpc-tenancy

<a name="ec2_ModifyVpcTenancy_cli_topic"></a>

The following code example shows how to use modify-vpc-tenancy.

AWS CLI
To modify the tenancy of a VPC
The following modify-vpc-tenancy example modifies the tenancy of VPC vpc-1a2b3c4d to default.

```
aws ec2 modify-vpc-tenancy \
    --vpc-id {{vpc-1a2b3c4d}} \
    --instance-tenancy {{default}}
```
Output:

```
{
    "ReturnValue": true
}
```
For more information, see [Change the instance tenancy of a VPC](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/change-tenancy-vpc.html) in the *Amazon EC2 User Guide*.
+  For API details, see [ModifyVpcTenancy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-vpc-tenancy.html) in *AWS CLI Command Reference*.

## modify-vpn-connection-options

<a name="ec2_ModifyVpnConnectionOptions_cli_topic"></a>

The following code example shows how to use modify-vpn-connection-options.

AWS CLI
To modify your VPN connection options
The following modify-vpn-connection-options example modifies the local IPv4 CIDR on the customer gateway side of the specified VPN connection.

```
aws ec2 modify-vpn-connection-options \
    --vpn-connection-id {{vpn-1122334455aabbccd}} \
    --local-ipv4-network-cidr {{10.0.0.0/16}}
```
Output:

## modify-vpn-connection-options (cont. 1)

```
{
    "VpnConnection": {
        "CustomerGatewayConfiguration": "...configuration information...",
        "CustomerGatewayId": "cgw-01234567abcde1234",
        "Category": "VPN",
        "State": "modifying",
        "Type": "ipsec.1",
        "VpnConnectionId": "vpn-1122334455aabbccd",
        "TransitGatewayId": "tgw-00112233445566aab",
        "Options": {
            "EnableAcceleration": false,
            "StaticRoutesOnly": true,
            "LocalIpv4NetworkCidr": "10.0.0.0/16",
            "RemoteIpv4NetworkCidr": "0.0.0.0/0",
            "TunnelInsideIpVersion": "ipv4"
        },
        "Routes": [],
        "Tags": [
            {
                "Key": "Name",
                "Value": "CanadaVPN"
            }
        ],
        "VgwTelemetry": [
            {
                "AcceptedRouteCount": 0,
                "LastStatusChange": "2020-07-29T10:35:11.000Z",
                "OutsideIpAddress": "203.0.113.3",
                "Status": "DOWN",
                "StatusMessage": ""
            },
            {
                "AcceptedRouteCount": 0,
                "LastStatusChange": "2020-09-02T09:09:33.000Z",
                "OutsideIpAddress": "203.0.113.5",
                "Status": "UP",
                "StatusMessage": ""
            }
        ]
    }
}
```
For more information, see [Modifying Site-to-Site VPN connection options](https://docs.aws.amazon.com/vpn/latest/s2svpn/modify-vpn-connection-options.html) in the *AWS Site-to-Site VPN User Guide*.
+  For API details, see [ModifyVpnConnectionOptions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-vpn-connection-options.html) in *AWS CLI Command Reference*.
