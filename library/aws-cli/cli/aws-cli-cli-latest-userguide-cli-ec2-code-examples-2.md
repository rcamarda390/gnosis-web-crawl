---
title: "Amazon EC2 examples using AWS CLI: accept-transit-gateway-peering-attachment"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: accept-transit-gateway-peering-attachment."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-3.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: accept-transit-gateway-peering-attachment.

## accept-transit-gateway-peering-attachment

<a name="ec2_AcceptTransitGatewayPeeringAttachment_cli_topic"></a>

The following code example shows how to use accept-transit-gateway-peering-attachment.

AWS CLI
To accept a transit gateway peering attachment
The following accept-transit-gateway-peering-attachment example accepts the specified transit gateway peering attachment. The --region parameter specifies the Region that the accepter transit gateway is located in.

```
aws ec2 accept-transit-gateway-peering-attachment \
    --transit-gateway-attachment-id {{tgw-attach-4455667788aabbccd}} \
    --region {{us-east-2}}
```
Output:

```
{
    "TransitGatewayPeeringAttachment": {
        "TransitGatewayAttachmentId": "tgw-attach-4455667788aabbccd",
        "RequesterTgwInfo": {
            "TransitGatewayId": "tgw-123abc05e04123abc",
            "OwnerId": "123456789012",
            "Region": "us-west-2"
        },
        "AccepterTgwInfo": {
            "TransitGatewayId": "tgw-11223344aabbcc112",
            "OwnerId": "123456789012",
            "Region": "us-east-2"
        },
        "State": "pending",
        "CreationTime": "2019-12-09T11:38:31.000Z"
    }
}
```
For more information, see [Transit Gateway Peering Attachments](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-peering.html) in the *Transit Gateways Guide*.
+  For API details, see [AcceptTransitGatewayPeeringAttachment](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/accept-transit-gateway-peering-attachment.html) in *AWS CLI Command Reference*.

## accept-transit-gateway-vpc-attachment

<a name="ec2_AcceptTransitGatewayVpcAttachment_cli_topic"></a>

The following code example shows how to use accept-transit-gateway-vpc-attachment.

AWS CLI
To accept a request to attach a VPC to a transit gateway.
The following accept-transit-gateway-vpc-attachment example accepts the request forte specified attachment.

```
aws ec2 accept-transit-gateway-vpc-attachment \
    --transit-gateway-attachment-id {{tgw-attach-0a34fe6b4fEXAMPLE}}
```
Output:

```
{
    "TransitGatewayVpcAttachment": {
        "TransitGatewayAttachmentId": "tgw-attach-0a34fe6b4fEXAMPLE",
        "TransitGatewayId": "tgw-0262a0e521EXAMPLE",
        "VpcId": "vpc-07e8ffd50fEXAMPLE",
        "VpcOwnerId": "123456789012",
        "State": "pending",
        "SubnetIds": [
            "subnet-0752213d59EXAMPLE"
        ],
        "CreationTime": "2019-07-10T17:33:46.000Z",
        "Options": {
            "DnsSupport": "enable",
            "Ipv6Support": "disable"
        }
    }
}
```
For more information, see [Transit Gateway Attachments to a VPC](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-vpc-attachments.html) in the *Transit Gateways Guide*.
+  For API details, see [AcceptTransitGatewayVpcAttachment](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/accept-transit-gateway-vpc-attachment.html) in *AWS CLI Command Reference*.

## accept-vpc-endpoint-connections

<a name="ec2_AcceptVpcEndpointConnections_cli_topic"></a>

The following code example shows how to use accept-vpc-endpoint-connections.

AWS CLI
To accept an interface endpoint connection request
The following accept-vpc-endpoint-connections example accepts the specified endpoint connection request for the specified endpoint service.

```
aws ec2 accept-vpc-endpoint-connections \
    --service-id {{vpce-svc-03d5ebb7d9579a2b3}} \
    --vpc-endpoint-ids {{vpce-0c1308d7312217abc}}
```
Output:

```
{
    "Unsuccessful": []
}
```
For more information, see [Configure an endpoint service](https://docs.aws.amazon.com/vpc/latest/privatelink/configure-endpoint-service.html#accept-reject-connection-requests) in the *AWS PrivateLink Guide*.
+  For API details, see [AcceptVpcEndpointConnections](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/accept-vpc-endpoint-connections.html) in *AWS CLI Command Reference*.
