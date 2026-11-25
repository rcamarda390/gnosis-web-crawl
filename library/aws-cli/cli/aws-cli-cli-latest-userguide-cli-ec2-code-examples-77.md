---
title: "Amazon EC2 examples using AWS CLI: delete-client-vpn-route"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: delete-client-vpn-route."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-76.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-78.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: delete-client-vpn-route.

## delete-client-vpn-route

<a name="ec2_DeleteClientVpnRoute_cli_topic"></a>

The following code example shows how to use delete-client-vpn-route.

AWS CLI
To delete a route for a Client VPN endpoint
The following delete-client-vpn-route example deletes the 0.0.0.0/0 route for the specified subnet of a Client VPN endpoint.

```
aws ec2 delete-client-vpn-route \
    --client-vpn-endpoint-id {{cvpn-endpoint-0123456789abcdef0}} \
    --destination-cidr-block {{0.0.0.0/0}} \
    --target-vpc-subnet-id {{subnet-0123456789abcabca}}
```
Output:

```
{
    "Status": {
        "Code": "deleting"
    }
}
```
For more information, see [Routes](https://docs.aws.amazon.com/vpn/latest/clientvpn-admin/cvpn-working-routes.html) in the *AWS Client VPN Administrator Guide*.
+  For API details, see [DeleteClientVpnRoute](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-client-vpn-route.html) in *AWS CLI Command Reference*.

## delete-coip-cidr

<a name="ec2_DeleteCoipCidr_cli_topic"></a>

The following code example shows how to use delete-coip-cidr.

AWS CLI
To delete a range of customer-owned IP (CoIP) addresses
The following delete-coip-cidr example deletes the specified range of CoIP addresses in the specified CoIP pool.

```
aws ec2 delete-coip-cidr \
    --cidr {{14.0.0.0/24}} \
    --coip-pool-id {{ipv4pool-coip-1234567890abcdefg}}
```
Output:

```
{
    "CoipCidr": {
        "Cidr": "14.0.0.0/24",
        "CoipPoolId": "ipv4pool-coip-1234567890abcdefg",
        "LocalGatewayRouteTableId": "lgw-rtb-abcdefg1234567890"
    }
}
```
For more information, see [Customer-owned IP addresses](https://docs.aws.amazon.com/outposts/latest/userguide/routing.html#ip-addressing) in the *AWS Outposts User Guide*.
+  For API details, see [DeleteCoipCidr](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-coip-cidr.html) in *AWS CLI Command Reference*.

## delete-coip-pool

<a name="ec2_DeleteCoipPool_cli_topic"></a>

The following code example shows how to use delete-coip-pool.

AWS CLI
To delete a pool of customer-owned IP (CoIP) addresses
The following delete-coip-pool example deletes a CoIP pool of CoIP addresses.

```
aws ec2 delete-coip-pool \
    --coip-pool-id {{ipv4pool-coip-1234567890abcdefg}}
```
Output:

```
{
    "CoipPool": {
        "PoolId": "ipv4pool-coip-1234567890abcdefg",
        "LocalGatewayRouteTableId": "lgw-rtb-abcdefg1234567890",
        "PoolArn": "arn:aws:ec2:us-west-2:123456789012:coip-pool/ipv4pool-coip-1234567890abcdefg"
    }
}
```
For more information, see [Customer-owned IP addresses](https://docs.aws.amazon.com/outposts/latest/userguide/routing.html#ip-addressing) in the *AWS Outposts User Guide*.
+  For API details, see [DeleteCoipPool](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-coip-pool.html) in *AWS CLI Command Reference*.

## delete-customer-gateway

<a name="ec2_DeleteCustomerGateway_cli_topic"></a>

The following code example shows how to use delete-customer-gateway.

AWS CLI
To delete a customer gateway
The following delete-customer-gateway example deletes the specified customer gateway.

```
aws ec2 delete-customer-gateway \
    --customer-gateway-id {{cgw-0e11f167}}
```
This command produces no output.
For more information, see [Delete an AWS Site-to-Site VPN connection and gateway](https://docs.aws.amazon.com/vpn/latest/s2svpn/delete-vpn.html) in the *AWS Site-to-Site VPN User Guide*.
+  For API details, see [DeleteCustomerGateway](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-customer-gateway.html) in *AWS CLI Command Reference*.
