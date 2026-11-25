---
title: "Amazon EC2 examples using AWS CLI: create-carrier-gateway"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: create-carrier-gateway."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-25.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-27.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: create-carrier-gateway.

## create-carrier-gateway

<a name="ec2_CreateCarrierGateway_cli_topic"></a>

The following code example shows how to use create-carrier-gateway.

AWS CLI
To create a carrier gateway
The following create-carrier-gateway example creates a carrier gateway for the specified VPC.

```
aws ec2 create-carrier-gateway \
    --vpc-id {{vpc-0c529aEXAMPLE1111}}
```
Output:

```
{
    "CarrierGateway": {
        "CarrierGatewayId": "cagw-0465cdEXAMPLE1111",
        "VpcId": "vpc-0c529aEXAMPLE1111",
        "State": "pending",
        "OwnerId": "123456789012"
    }
}
```
For more information, see [Carrier gateways](https://docs.aws.amazon.com/wavelength/latest/developerguide/carrier-gateways.html) in the *AWS Wavelength User Guide*.
+  For API details, see [CreateCarrierGateway](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-carrier-gateway.html) in *AWS CLI Command Reference*.

## create-client-vpn-endpoint

<a name="ec2_CreateClientVpnEndpoint_cli_topic"></a>

The following code example shows how to use create-client-vpn-endpoint.

AWS CLI
To create a Client VPN endpoint
The following create-client-vpn-endpoint example creates a Client VPN endpoint that uses mutual authentication and specifies a value for the client CIDR block.

```
aws ec2 create-client-vpn-endpoint \
    --client-cidr-block {{"172.31.0.0/16"}} \
    --server-certificate-arn {{arn:aws:acm:us-west-2:123456789012:certificate/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --authentication-options {{Type=certificate-authentication,MutualAuthentication={ClientRootCertificateChainArn=arn:aws:acm:us-west-2:123456789012:certificate/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}} \
    --connection-log-options {{Enabled=false}}
```
Output:

```
{
    "ClientVpnEndpointId": "cvpn-endpoint-123456789012abcde",
    "Status": {
        "Code": "pending-associate"
    },
    "DnsName": "cvpn-endpoint-123456789012abcde.prod.clientvpn.us-west-2.amazonaws.com"
}
```
For more information, see [Client VPN Endpoints](https://docs.aws.amazon.com/vpn/latest/clientvpn-admin/cvpn-working-endpoints.html) in the *AWS Client VPN Administrator Guide*.
+  For API details, see [CreateClientVpnEndpoint](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-client-vpn-endpoint.html) in *AWS CLI Command Reference*.

## create-client-vpn-route

<a name="ec2_CreateClientVpnRoute_cli_topic"></a>

The following code example shows how to use create-client-vpn-route.

AWS CLI
To create a route for a Client VPN endpoint
The following create-client-vpn-route example adds a route to the internet (0.0.0.0/0) for the specified subnet of the Client VPN endpoint.

```
aws ec2 create-client-vpn-route \
    --client-vpn-endpoint-id {{cvpn-endpoint-123456789012abcde}} \
    --destination-cidr-block {{0.0.0.0/0}}  \
    --target-vpc-subnet-id {{subnet-0123456789abcabca}}
```
Output:

```
{
    "Status": {
        "Code": "creating"
    }
}
```
For more information, see [Routes](https://docs.aws.amazon.com/vpn/latest/clientvpn-admin/cvpn-working-routes.html) in the *AWS Client VPN Administrator Guide*.
+  For API details, see [CreateClientVpnRoute](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-client-vpn-route.html) in *AWS CLI Command Reference*.
