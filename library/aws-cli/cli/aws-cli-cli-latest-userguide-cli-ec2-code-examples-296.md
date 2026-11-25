---
title: "Amazon EC2 examples using AWS CLI: replace-route-table-association"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: replace-route-table-association."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-295.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-297.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: replace-route-table-association.

## replace-route-table-association

<a name="ec2_ReplaceRouteTableAssociation_cli_topic"></a>

The following code example shows how to use replace-route-table-association.

AWS CLI
To replace the route table associated with a subnet
The following replace-route-table-association example associates the specified route table with the subnet for the specified route table association.

```
aws ec2 replace-route-table-association \
    --association-id {{rtbassoc-781d0d1a}} \
    --route-table-id {{rtb-22574640}}
```
Output:

```
{
    "NewAssociationId": "rtbassoc-3a1f0f58"
}
```
For more information, see [Manage subnet route tables](https://docs.aws.amazon.com/vpc/latest/userguide/WorkWithRouteTables.html) in the *Amazon VPC User Guide*.
+  For API details, see [ReplaceRouteTableAssociation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/replace-route-table-association.html) in *AWS CLI Command Reference*.

## replace-route

<a name="ec2_ReplaceRoute_cli_topic"></a>

The following code example shows how to use replace-route.

AWS CLI
To replace a route
The following replace-route example replaces the specified route in the specified route table. The new route matches the specified CIDR and sends the traffic to the specified virtual private gateway.

```
aws ec2 replace-route \
    --route-table-id {{rtb-22574640}} \
    --destination-cidr-block {{10.0.0.0/16}} \
    --gateway-id {{vgw-9a4cacf3}}
```
This command produces no output.
For more information, see [Manage subnet route tables](https://docs.aws.amazon.com/vpc/latest/userguide/WorkWithRouteTables.html) in the *Amazon VPC User Guide*.
+  For API details, see [ReplaceRoute](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/replace-route.html) in *AWS CLI Command Reference*.

## replace-transit-gateway-route

<a name="ec2_ReplaceTransitGatewayRoute_cli_topic"></a>

The following code example shows how to use replace-transit-gateway-route.

AWS CLI
To replace the specified route in the specified transit gateway route table
The following replace-transit-gateway-route example replaces the route in the specified transit gateway route table.

```
aws ec2 replace-transit-gateway-route \
    --destination-cidr-block {{10.0.2.0/24}} \
    --transit-gateway-attachment-id {{tgw-attach-09b52ccdb5EXAMPLE}} \
    --transit-gateway-route-table-id {{tgw-rtb-0a823edbdeEXAMPLE}}
```
Output:

```
{
    "Route": {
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
    }
}
```
For more information, see [Transit gateway route tables](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-route-tables.html) in the *Transit Gateways Guide*.
+  For API details, see [ReplaceTransitGatewayRoute](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/replace-transit-gateway-route.html) in *AWS CLI Command Reference*.

## report-instance-status

<a name="ec2_ReportInstanceStatus_cli_topic"></a>

The following code example shows how to use report-instance-status.

AWS CLI
To report status feedback for an instance
The following report-instance-status example reports status feedback for the specified instance.

```
aws ec2 report-instance-status \
    --instances {{i-1234567890abcdef0}} \
    --status {{impaired}} \
    --reason-codes {{unresponsive}}
```
This command produces no output.
For more information, see [Status checks for Amazon EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/monitoring-system-instance-status-check.html) in the *Amazon EC2 User Guide*.
+  For API details, see [ReportInstanceStatus](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/report-instance-status.html) in *AWS CLI Command Reference*.
