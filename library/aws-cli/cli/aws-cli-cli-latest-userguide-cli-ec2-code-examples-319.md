---
title: "Amazon EC2 examples using AWS CLI: search-transit-gateway-multicast-groups"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: search-transit-gateway-multicast-groups."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-318.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-320.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: search-transit-gateway-multicast-groups.

## search-transit-gateway-multicast-groups

<a name="ec2_SearchTransitGatewayMulticastGroups_cli_topic"></a>

The following code example shows how to use search-transit-gateway-multicast-groups.

AWS CLI
To search one or more transit gateway multicast groups and return the group membership information
The following search-transit-gateway-multicast-groups example returns the group membership of the specified multicast group.

```
aws ec2 search-transit-gateway-multicast-groups \
    --transit-gateway-multicast-domain-id {{tgw-mcast-domain-000fb24d04EXAMPLE}}
```
Output:

```
{
    "MulticastGroups": [
        {
            "GroupIpAddress": "224.0.1.0",
            "TransitGatewayAttachmentId": "tgw-attach-0372e72386EXAMPLE",
            "SubnetId": "subnet-0187aff814EXAMPLE",
            "ResourceId": "vpc-0065acced4EXAMPLE",
            "ResourceType": "vpc",
            "NetworkInterfaceId": "eni-03847706f6EXAMPLE",
            "GroupMember": false,
            "GroupSource": true,
            "SourceType": "static"
        }
    ]
}
```
For more information, see [Multicast on transit gateways](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-multicast-overview.html) in the *Transit Gateways Guide*.
+  For API details, see [SearchTransitGatewayMulticastGroups](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/search-transit-gateway-multicast-groups.html) in *AWS CLI Command Reference*.

## search-transit-gateway-routes

<a name="ec2_SearchTransitGatewayRoutes_cli_topic"></a>

The following code example shows how to use search-transit-gateway-routes.

AWS CLI
To search for routes in the specified transit gateway route table
The following search-transit-gateway-routes example returns all the routes that are of type static in the specified route table.

```
aws ec2 search-transit-gateway-routes \
    --transit-gateway-route-table-id {{tgw-rtb-0a823edbdeEXAMPLE}} \
    --filters {{"Name=type,Values=static"}}
```
Output:

```
{
    "Routes": [
        {
            "DestinationCidrBlock": "10.0.2.0/24",
            "TransitGatewayAttachments": [
                {
                    "ResourceId": "vpc-4EXAMPLE",
                    "TransitGatewayAttachmentId": "tgw-attach-09b52ccdb5EXAMPLE",
                    "ResourceType": "vpc"
                }
            ],
            "Type": "static",
            "State": "active"
        },
        {
            "DestinationCidrBlock": "10.1.0.0/24",
            "TransitGatewayAttachments": [
                {
                    "ResourceId": "vpc-4EXAMPLE",
                    "TransitGatewayAttachmentId": "tgw-attach-09b52ccdb5EXAMPLE",
                    "ResourceType": "vpc"
                }
            ],
            "Type": "static",
            "State": "active"
        }
    ],
    "AdditionalRoutesAvailable": false
}
```
For more information, see [Transit gateway route tables](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-route-tables.html) in the *Transit Gateways Guide*.
+  For API details, see [SearchTransitGatewayRoutes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/search-transit-gateway-routes.html) in *AWS CLI Command Reference*.

## send-diagnostic-interrupt

<a name="ec2_SendDiagnosticInterrupt_cli_topic"></a>

The following code example shows how to use send-diagnostic-interrupt.

AWS CLI
To send a diagnostic interrupt
The following send-diagnostic-interrupt example sends a diagnostic interrupt to the specified instance.

```
aws ec2 send-diagnostic-interrupt \
    --instance-id {{i-1234567890abcdef0}}
```
This command produces no output.
For more information, see [Send a diagnostic interrupt to debug an unreachable Amazon EC2 instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/diagnostic-interrupt.html) in the *Amazon EC2 User Guide*.
+  For API details, see [SendDiagnosticInterrupt](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/send-diagnostic-interrupt.html) in *AWS CLI Command Reference*.
