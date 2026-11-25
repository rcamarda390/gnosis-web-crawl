---
title: "Amazon EC2 examples using AWS CLI: reject-transit-gateway-vpc-attachment"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: reject-transit-gateway-vpc-attachment."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-292.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-294.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: reject-transit-gateway-vpc-attachment.

## reject-transit-gateway-vpc-attachment

<a name="ec2_RejectTransitGatewayVpcAttachment_cli_topic"></a>

The following code example shows how to use reject-transit-gateway-vpc-attachment.

AWS CLI
To reject a transit gateway VPC attachment
The following reject-transit-gateway-vpc-attachment example rejects the specified transit gateway VPC attachment.

```
aws ec2 reject-transit-gateway-vpc-attachment \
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
For more information, see [Transit gateway attachments to a VPC](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-vpc-attachments.html) in the *Transit Gateways Guide*.
+  For API details, see [RejectTransitGatewayVpcAttachment](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/reject-transit-gateway-vpc-attachment.html) in *AWS CLI Command Reference*.

## reject-vpc-endpoint-connections

<a name="ec2_RejectVpcEndpointConnections_cli_topic"></a>

The following code example shows how to use reject-vpc-endpoint-connections.

AWS CLI
To reject an interface endpoint connection request
The following reject-vpc-endpoint-connections example rejects the specified endpoint connection request for the specified endpoint service.

```
aws ec2 reject-vpc-endpoint-connections \
    --service-id {{vpce-svc-03d5ebb7d9579a2b3}} \
    --vpc-endpoint-ids {{vpce-0c1308d7312217abc}}
```
Output:

```
{
    "Unsuccessful": []
}
```
For more information, see [Configure an endpoint service](https://docs.aws.amazon.com/vpc/latest/privatelink/configure-endpoint-service.html#accept-reject-connection-requests) in the *AWS PrivateLink User Guide*.
+  For API details, see [RejectVpcEndpointConnections](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/reject-vpc-endpoint-connections.html) in *AWS CLI Command Reference*.

## reject-vpc-peering-connection

<a name="ec2_RejectVpcPeeringConnection_cli_topic"></a>

The following code example shows how to use reject-vpc-peering-connection.

AWS CLI
To reject a VPC peering connection
The following reject-vpc-peering-connection example rejects the specified VPC peering connection request.

```
aws ec2 reject-vpc-peering-connection \
    --vpc-peering-connection-id {{pcx-1a2b3c4d}}
```
Output:

```
{
    "Return": true
}
```
For more information, see [Accept or reject a VPC peering connection](https://docs.aws.amazon.com/vpc/latest/peering/accept-vpc-peering-connection.html) in the *Amazon VPC Peering Guide*.
+  For API details, see [RejectVpcPeeringConnection](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/reject-vpc-peering-connection.html) in *AWS CLI Command Reference*.
