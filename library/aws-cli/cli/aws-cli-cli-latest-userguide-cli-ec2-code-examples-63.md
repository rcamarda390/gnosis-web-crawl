---
title: "Amazon EC2 examples using AWS CLI: create-transit-gateway"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: create-transit-gateway."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-62.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-64.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: create-transit-gateway.

## create-transit-gateway

<a name="ec2_CreateTransitGateway_cli_topic"></a>

The following code example shows how to use create-transit-gateway.

AWS CLI
To create a transit gateway
The following create-transit-gateway example creates a transit gateway.

```
aws ec2 create-transit-gateway \
    --description {{MyTGW}} \
    --options {{AmazonSideAsn=64516,AutoAcceptSharedAttachments=enable,DefaultRouteTableAssociation=enable,DefaultRouteTablePropagation=enable,VpnEcmpSupport=enable,DnsSupport=enable}}
```
Output:

```
{
    "TransitGateway": {
        "TransitGatewayId": "tgw-0262a0e521EXAMPLE",
        "TransitGatewayArn": "arn:aws:ec2:us-west-2:123456789012:transit-gateway/tgw-0262a0e521EXAMPLE",
        "State": "pending",
        "OwnerId": "123456789012",
        "Description": "MyTGW",
        "CreationTime": "2019-07-10T14:02:12.000Z",
        "Options": {
            "AmazonSideAsn": 64516,
            "AutoAcceptSharedAttachments": "enable",
            "DefaultRouteTableAssociation": "enable",
            "AssociationDefaultRouteTableId": "tgw-rtb-018774adf3EXAMPLE",
            "DefaultRouteTablePropagation": "enable",
            "PropagationDefaultRouteTableId": "tgw-rtb-018774adf3EXAMPLE",
            "VpnEcmpSupport": "enable",
            "DnsSupport": "enable"
        }
    }
}
```
For more information, see [Create a transit gateway](https://docs.aws.amazon.com/vpc/latest/tgw/create-tgw.html) in the *Transit Gateways Guide*.
+  For API details, see [CreateTransitGateway](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-transit-gateway.html) in *AWS CLI Command Reference*.

## create-verified-access-endpoint

<a name="ec2_CreateVerifiedAccessEndpoint_cli_topic"></a>

The following code example shows how to use create-verified-access-endpoint.

AWS CLI
To create a Verified Access endpoint
The following create-verified-access-endpoint example creates a Verified Access endpoint for the specified Verified Access group. The specified network interface and security group must belong to the same VPC.

```
aws ec2 create-verified-access-endpoint \
    --verified-access-group-id {{vagr-0dbe967baf14b7235}} \
    --endpoint-type {{network-interface}} \
    --attachment-type {{vpc}} \
    --domain-certificate-arn {{arn:aws:acm:us-west-2:123456789012:certificate/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --application-domain {{example.com}} \
    --endpoint-domain-prefix {{my-ava-app}} \
    --security-group-ids {{sg-004915970c4c8f13a}} \
    --network-interface-options {{NetworkInterfaceId=eni-0aec70418c8d87a0f,Protocol=https,Port=443}} \
    --tag-specifications {{ResourceType=verified-access-endpoint,Tags=[{Key=Name,Value=my-va-endpoint}]}}
```
Output:
