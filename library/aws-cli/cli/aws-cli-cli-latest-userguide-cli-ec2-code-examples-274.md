---
title: "Amazon EC2 examples using AWS CLI: modify-spot-fleet-request"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: modify-spot-fleet-request."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-273.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-275.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: modify-spot-fleet-request.

## modify-spot-fleet-request

<a name="ec2_ModifySpotFleetRequest_cli_topic"></a>

The following code example shows how to use modify-spot-fleet-request.

AWS CLI
To modify a Spot fleet request
The following modify-spot-fleet-request example updates the target capacity of the specified Spot fleet request.

```
aws ec2 modify-spot-fleet-request \
    --target-capacity {{20}} \
    --spot-fleet-request-id {{sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE}}
```
Output:

```
{
    "Return": true
}
```
The following modify-spot-fleet-request example decreases the target capacity of the specified Spot fleet request without terminating any Spot Instances as a result.

```
aws ec2 modify-spot-fleet-request \
    --target-capacity {{10}} \
    --excess-capacity-termination-policy {{NoTermination}} \
    --spot-fleet-request-id {{sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE}}
```
Output:

```
{
    "Return": true
}
```
For more information, see [Modify a Spot Fleet request](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/modify-spot-fleet.html) in the *Amazon EC2 User Guide*.
+  For API details, see [ModifySpotFleetRequest](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-spot-fleet-request.html) in *AWS CLI Command Reference*.

## modify-subnet-attribute

<a name="ec2_ModifySubnetAttribute_cli_topic"></a>

The following code example shows how to use modify-subnet-attribute.

AWS CLI
Example 1: To change a subnet's public IPv4 addressing behavior
The following modify-subnet-attribute example modifies subnet-1a2b3c4d to specify that all instances launched into this subnet are assigned a public IPv4 address.

```
aws ec2 modify-subnet-attribute \
    --subnet-id {{subnet-1a2b3c4d}} \
    --map-public-ip-on-launch
```
This command produces no output.
For more information, see [Modify the IP addressing attributes of your subnet](https://docs.aws.amazon.com/vpc/latest/userguide/subnet-public-ip.html) in the *Amazon VPC User Guide*.
Example 2: To change a subnet's IPv6 addressing behavior
The following modify-subnet-attribute example modifies subnet-1a2b3c4d to specify that all instances launched into this subnet are assigned an IPv6 address from the range of the subnet.

```
aws ec2 modify-subnet-attribute \
    --subnet-id {{subnet-1a2b3c4d}} \
    --assign-ipv6-address-on-creation
```
This command produces no output.
For more information, see [IP addressing for your VPCs and subnets](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-ip-addressing.html) in the *Amazon VPC User Guide*.
+  For API details, see [ModifySubnetAttribute](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-subnet-attribute.html) in *AWS CLI Command Reference*.
