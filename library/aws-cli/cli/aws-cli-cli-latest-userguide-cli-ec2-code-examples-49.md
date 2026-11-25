---
title: "Amazon EC2 examples using AWS CLI: create-restore-image-task"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: create-restore-image-task."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-48.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-50.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: create-restore-image-task.

## create-restore-image-task

<a name="ec2_CreateRestoreImageTask_cli_topic"></a>

The following code example shows how to use create-restore-image-task.

AWS CLI
To restore an AMI from an S3 bucket
The following create-restore-image-task example restores an AMI from an S3 bucket. Use the values for S3ObjectKey  and Bucket from the describe-store-image-tasks output, specify the object key of the AMI and the name of the S3 bucket to which the AMI was copied, and specify the name for the restored AMI. The name must be unique for AMIs in the Region for this account. The restored AMI will receive a new AMI ID.

```
aws ec2 create-restore-image-task \
    --object-key {{ami-1234567890abcdef0.bin}} \
    --bucket {{amzn-s3-demo-bucket}} \
    --name '{{New AMI Name}}'
```
Output:

```
{
    "ImageId": "ami-0eab20fe36f83e1a8"
}
```
For more information, see [Store and restore an AMI using S3](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ami-store-restore.html) in the *Amazon EC2 User Guide*.
+  For API details, see [CreateRestoreImageTask](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-restore-image-task.html) in *AWS CLI Command Reference*.

## create-route-table

<a name="ec2_CreateRouteTable_cli_topic"></a>

The following code example shows how to use create-route-table.

AWS CLI
To create a route table
The following create-route-table example creates a route table for the specified VPC.

```
aws ec2 create-route-table \
    --vpc-id {{vpc-a01106c2}}
```
Output:

```
{
    "RouteTable": {
        "Associations": [],
        "RouteTableId": "rtb-22574640",
        "VpcId": "vpc-a01106c2",
        "PropagatingVgws": [],
        "Tags": [],
        "Routes": [
            {
                "GatewayId": "local",
                "DestinationCidrBlock": "10.0.0.0/16",
                "State": "active"
            }
        ]
    }
}
```
For more information, see [Create a route table for your VPC](https://docs.aws.amazon.com/vpc/latest/userguide/create-vpc-route-table.html) in the *Amazon VPC User Guide*.
+  For API details, see [CreateRouteTable](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-route-table.html) in *AWS CLI Command Reference*.

## create-route

<a name="ec2_CreateRoute_cli_topic"></a>

The following code example shows how to use create-route.

AWS CLI
To create a route
The following create-route example creates a route for the specified route table. The route matches all IPv4 traffic (0.0.0.0/0) and routes it to the specified Internet gateway.

```
aws ec2 create-route \
    --route-table-id {{rtb-22574640}} \
    --destination-cidr-block {{0.0.0.0/0}} \
    --gateway-id {{igw-c0a643a9}}
```
Output:

```
{
    "Return": true
}
```
For more information, see [Configure route tables](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Route_Tables.html) in the *Amazon VPC User Guide*.
The following create-route example creates a route in route table rtb-g8ff4ea2. The route matches traffic for the IPv4 CIDR block 10.0.0.0/16 and routes it to VPC peering connection, pcx-1a2b3c4d. This route enables traffic to be directed to the peer VPC in the VPC peering connection.

```
aws ec2 create-route \
    --route-table-id {{rtb-g8ff4ea2}} \
    --destination-cidr-block {{10.0.0.0/16}} \
    --vpc-peering-connection-id {{pcx-1a2b3c4d}}
```
Output:

```
{
    "Return": true
}
```
For more information, see [Update your route tables for a VPC peering connection](https://docs.aws.amazon.com/vpc/latest/peering/vpc-peering-routing.html) in the *Amazon VPC Peering Guide*.
The following create-route example creates a route in the specified route table that matches all IPv6 traffic (::/0) and routes it to the specified egress-only Internet gateway.

```
aws ec2 create-route \
    --route-table-id {{rtb-dce620b8}} \
    --destination-ipv6-cidr-block {{::/0}} \
    --egress-only-internet-gateway-id {{eigw-01eadbd45ecd7943f}}
```
Output:
