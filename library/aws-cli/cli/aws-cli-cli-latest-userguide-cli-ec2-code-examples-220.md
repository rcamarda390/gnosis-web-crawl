---
title: "Amazon EC2 examples using AWS CLI: disable-serial-console-access"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: disable-serial-console-access."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-219.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-221.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: disable-serial-console-access.

## disable-serial-console-access

<a name="ec2_DisableSerialConsoleAccess_cli_topic"></a>

The following code example shows how to use disable-serial-console-access.

AWS CLI
To disable access to the EC2 serial console for your account
The following disable-serial-console-access example disables account access to the serial console.

```
aws ec2 disable-serial-console-access
```
Output:

```
{
    "SerialConsoleAccessEnabled": false
}
```
For more information, see [EC2 Serial Console](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-serial-console.html) in the *Amazon EC2 User Guide*.
+  For API details, see [DisableSerialConsoleAccess](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/disable-serial-console-access.html) in *AWS CLI Command Reference*.

## disable-snapshot-block-public-access

<a name="ec2_DisableSnapshotBlockPublicAccess_cli_topic"></a>

The following code example shows how to use disable-snapshot-block-public-access.

AWS CLI
To disable block public access for snapshots
The following disable-snapshot-block-public-access example disables block public access for snapshots to allow public sharing of your snapshots.

```
aws ec2 disable-snapshot-block-public-access
```
Output:

```
{
    "State": "unblocked"
}
```
For more information, see [Block public access for snapshots](https://docs.aws.amazon.com/ebs/latest/userguide/block-public-access-snapshots.html) in the *Amazon EBS User Guide*.
+  For API details, see [DisableSnapshotBlockPublicAccess](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/disable-snapshot-block-public-access.html) in *AWS CLI Command Reference*.

## disable-transit-gateway-route-table-propagation

<a name="ec2_DisableTransitGatewayRouteTablePropagation_cli_topic"></a>

The following code example shows how to use disable-transit-gateway-route-table-propagation.

AWS CLI
To disable a transit gateway attachment to propagate routes to the specified propagation route table
The following disable-transit-gateway-route-table-propagation example disables the specified attachment to propagate routes to the specified propagation route table.

```
aws ec2 disable-transit-gateway-route-table-propagation \
    --transit-gateway-route-table-id {{tgw-rtb-0a823edbdeEXAMPLE}} \
    --transit-gateway-attachment-id {{tgw-attach-09b52ccdb5EXAMPLE}}
```
Output:

```
{
    "Propagation": {
        "TransitGatewayAttachmentId": "tgw-attach-09b52ccdb5EXAMPLE",
        "ResourceId": "vpc-4d7de228",
        "ResourceType": "vpc",
        "TransitGatewayRouteTableId": "tgw-rtb-0a823edbdeEXAMPLE",
        "State": "disabled"
    }
}
```
For more information, see [Transit gateway route tables](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-route-tables.html) in the *Transit Gateways Guide*.
+  For API details, see [DisableTransitGatewayRouteTablePropagation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/disable-transit-gateway-route-table-propagation.html) in *AWS CLI Command Reference*.

## disable-vgw-route-propagation

<a name="ec2_DisableVgwRoutePropagation_cli_topic"></a>

The following code example shows how to use disable-vgw-route-propagation.

AWS CLI
To disable route propagation
The following disable-vgw-route-propagation example disables the specified virtual private gateway from propagating static routes to the specified route table.

```
aws ec2 disable-vgw-route-propagation \
    --route-table-id {{rtb-22574640}} \
    --gateway-id {{vgw-9a4cacf3}}
```
This command produces no output.
For more information, see [Enable or disable route propagation](https://docs.aws.amazon.com/vpc/latest/userguide/WorkWithRouteTables.html#EnableDisableRouteProp) in the *Amazon VPC User Guide*.
+  For API details, see [DisableVgwRoutePropagation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/disable-vgw-route-propagation.html) in *AWS CLI Command Reference*.
