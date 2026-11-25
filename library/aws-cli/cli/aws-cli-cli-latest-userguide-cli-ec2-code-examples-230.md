---
title: "Amazon EC2 examples using AWS CLI: enable-transit-gateway-route-table-propagation"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: enable-transit-gateway-route-table-propagation."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-229.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-231.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: enable-transit-gateway-route-table-propagation.

## enable-transit-gateway-route-table-propagation

<a name="ec2_EnableTransitGatewayRouteTablePropagation_cli_topic"></a>

The following code example shows how to use enable-transit-gateway-route-table-propagation.

AWS CLI
To enable a transit gateway attachment to propagate routes to the specified propagation route table
The following enable-transit-gateway-route-table-propagation example enables the specified attachment to propagate routes to the specified propagation route table.

```
aws ec2 enable-transit-gateway-route-table-propagation \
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
+  For API details, see [EnableTransitGatewayRouteTablePropagation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/enable-transit-gateway-route-table-propagation.html) in *AWS CLI Command Reference*.

## enable-vgw-route-propagation

<a name="ec2_EnableVgwRoutePropagation_cli_topic"></a>

The following code example shows how to use enable-vgw-route-propagation.

AWS CLI
To enable route propagation
The following enable-vgw-route-propagation example enables the specified virtual private gateway to propagate static routes to the specified route table.

```
aws ec2 enable-vgw-route-propagation \
    --route-table-id {{rtb-22574640}} \
    --gateway-id {{vgw-9a4cacf3}}
```
This command produces no output.
For more information, see [Manage subnet route tables](https://docs.aws.amazon.com/vpc/latest/userguide/WorkWithRouteTables.html#EnableDisableRouteProp) in the *Amazon VPC User Guide*.
+  For API details, see [EnableVgwRoutePropagation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/enable-vgw-route-propagation.html) in *AWS CLI Command Reference*.

## enable-volume-io

<a name="ec2_EnableVolumeIo_cli_topic"></a>

The following code example shows how to use enable-volume-io.

AWS CLI
To enable I/O for a volume
The following enable-volume-io example enables I/O on volume vol-1234567890abcdef0.

```
aws ec2 enable-volume-io \
    --volume-id {{vol-1234567890abcdef0}}
```
This command produces no output.
For more information, see [Work with an impaired Amazon EBS volume](https://docs.aws.amazon.com/ebs/latest/userguide/work_volumes_impaired.html) in the *Amazon EBS User Guide*.
+  For API details, see [EnableVolumeIo](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/enable-volume-io.html) in *AWS CLI Command Reference*.

## enable-vpc-classic-link-dns-support

<a name="ec2_EnableVpcClassicLinkDnsSupport_cli_topic"></a>

The following code example shows how to use enable-vpc-classic-link-dns-support.

AWS CLI
To enable ClassicLink DNS support for a VPC
The following enable-vpc-classic-link-dns-support example enables ClassicLink DNS support for vpc-88888888.

```
aws ec2 enable-vpc-classic-link-dns-support \
    --vpc-id {{vpc-88888888}}
```
Output:

```
{
    "Return": true
}
```
+  For API details, see [EnableVpcClassicLinkDnsSupport](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/enable-vpc-classic-link-dns-support.html) in *AWS CLI Command Reference*.

## enable-vpc-classic-link

<a name="ec2_EnableVpcClassicLink_cli_topic"></a>

The following code example shows how to use enable-vpc-classic-link.

AWS CLI
To enable a VPC for ClassicLink
The following enable-vpc-classic-link example enables vpc-88888888 for ClassicLink.

```
aws ec2 enable-vpc-classic-link \
    --vpc-id {{vpc-88888888}}
```
Output:

```
{
    "Return": true
}
```
+  For API details, see [EnableVpcClassicLink](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/enable-vpc-classic-link.html) in *AWS CLI Command Reference*.
