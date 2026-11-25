---
title: "Amazon EC2 examples using AWS CLI: create-vpn-gateway"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: create-vpn-gateway."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-75.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-77.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: create-vpn-gateway.

## create-vpn-gateway

<a name="ec2_CreateVpnGateway_cli_topic"></a>

The following code example shows how to use create-vpn-gateway.

AWS CLI
Example 1: To create a virtual private gateway
The following create-vpn-gateway example creates a virtual private gateway.

```
aws ec2 create-vpn-gateway \
    --type {{ipsec.1}}
```
Output:

```
{
    "VpnGateway": {
        "AmazonSideAsn": 64512,
        "State": "available",
        "Type": "ipsec.1",
        "VpnGatewayId": "vgw-9a4cacf3",
        "VpcAttachments": []
    }
}
```
For more information, see [How AWS Site-to-Site VPN works](https://docs.aws.amazon.com/vpn/latest/s2svpn/how_it_works.html) in the *AWS Site-to-Site VPN User Guide*.
Example 2: To create a virtual private gateway with a specific Amazon-side ASN
The following create-vpn-gateway example creates a virtual private gateway and specifies the Autonomous System Number (ASN) for the Amazon side of the BGP session.

```
aws ec2 create-vpn-gateway \
    --type {{ipsec.1}} \
    --amazon-side-asn {{65001}}
```
Output:

```
{
    "VpnGateway": {
        "AmazonSideAsn": 65001,
        "State": "available",
        "Type": "ipsec.1",
        "VpnGatewayId": "vgw-9a4cacf3",
        "VpcAttachments": []
    }
}
```
For more information, see [How AWS Site-to-Site VPN works](https://docs.aws.amazon.com/vpn/latest/s2svpn/how_it_works.html) in the *AWS Site-to-Site VPN User Guide*.
+  For API details, see [CreateVpnGateway](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-vpn-gateway.html) in *AWS CLI Command Reference*.

## delete-carrier-gateway

<a name="ec2_DeleteCarrierGateway_cli_topic"></a>

The following code example shows how to use delete-carrier-gateway.

AWS CLI
To delete your carrier gateway
The following delete-carrier-gateway example deletes the specified carrier gateway.

```
aws ec2 delete-carrier-gateway \
    --carrier-gateway-id {{cagw-0465cdEXAMPLE1111}}
```
Output:

```
{
    "CarrierGateway": {
        "CarrierGatewayId": "cagw-0465cdEXAMPLE1111",
        "VpcId": "vpc-0c529aEXAMPLE1111",
        "State": "deleting",
        "OwnerId": "123456789012"
    }
}
```
For more information, see [Carrier gateways](https://docs.aws.amazon.com/vpc/latest/userguide/Carrier_Gateway.html) in the *Amazon Virtual Private Cloud User Guide*.
+  For API details, see [DeleteCarrierGateway](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-carrier-gateway.html) in *AWS CLI Command Reference*.

## delete-client-vpn-endpoint

<a name="ec2_DeleteClientVpnEndpoint_cli_topic"></a>

The following code example shows how to use delete-client-vpn-endpoint.

AWS CLI
To delete a Client VPN endpoint
The following delete-client-vpn-endpoint example deletes the specified Client VPN endpoint.

```
aws ec2 delete-client-vpn-endpoint \
    --client-vpn-endpoint-id {{cvpn-endpoint-0123456789abcdef0}}
```
Output:

```
{
    "Status": {
        "Code": "deleting"
    }
}
```
For more information, see [Client VPN Endpoints](https://docs.aws.amazon.com/vpn/latest/clientvpn-admin/cvpn-working-endpoints.html) in the *AWS Client VPN Administrator Guide*.
+  For API details, see [DeleteClientVpnEndpoint](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-client-vpn-endpoint.html) in *AWS CLI Command Reference*.
