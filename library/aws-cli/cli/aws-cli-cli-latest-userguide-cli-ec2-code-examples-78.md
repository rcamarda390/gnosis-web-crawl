---
title: "Amazon EC2 examples using AWS CLI: delete-dhcp-options"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: delete-dhcp-options."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-77.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-79.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: delete-dhcp-options.

## delete-dhcp-options

<a name="ec2_DeleteDhcpOptions_cli_topic"></a>

The following code example shows how to use delete-dhcp-options.

AWS CLI
To delete a DHCP options set
The following delete-dhcp-options example deletes the specified DHCP options set.

```
aws ec2 delete-dhcp-options \
    --dhcp-options-id {{dopt-d9070ebb}}
```
This command produces no output.
For more information, see [Work with DHCP option sets](https://docs.aws.amazon.com/vpc/latest/userguide/DHCPOptionSet.html) in the *Amazon VPC User Guide*.
+  For API details, see [DeleteDhcpOptions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-dhcp-options.html) in *AWS CLI Command Reference*.

## delete-egress-only-internet-gateway

<a name="ec2_DeleteEgressOnlyInternetGateway_cli_topic"></a>

The following code example shows how to use delete-egress-only-internet-gateway.

AWS CLI
To delete an egress-only Internet gateway
The following delete-egress-only-internet-gateway example deletes the specified egress-only Internet gateway.

```
aws ec2 delete-egress-only-internet-gateway \
    --egress-only-internet-gateway-id {{eigw-01eadbd45ecd7943f}}
```
Output:

```
{
    "ReturnCode": true
}
```
For more information, see [Enable outbound IPv6 traffic using an egress-only internet gateway](https://docs.aws.amazon.com/vpc/latest/userguide/egress-only-internet-gateway.html) in the *Amazon VPC User Guide*.
+  For API details, see [DeleteEgressOnlyInternetGateway](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-egress-only-internet-gateway.html) in *AWS CLI Command Reference*.

## delete-fleets

<a name="ec2_DeleteFleets_cli_topic"></a>

The following code example shows how to use delete-fleets.

AWS CLI
Example 1: To delete an EC2 Fleet and terminate the associated instances
The following delete-fleets example deletes the specified EC2 Fleet and terminates the associated On-Demand Instances and Spot Instances.

```
aws ec2 delete-fleets \
    --fleet-ids {{fleet-12a34b55-67cd-8ef9-ba9b-9208dEXAMPLE}} \
    --terminate-instances
```
Output:

```
{
    "SuccessfulFleetDeletions": [
        {
            "CurrentFleetState": "deleted_terminating",
            "PreviousFleetState": "active",
            "FleetId": "fleet-12a34b55-67cd-8ef9-ba9b-9208dEXAMPLE"
        }
    ],
    "UnsuccessfulFleetDeletions": []
}
```
For more information, see [Delete an EC2 Fleet request and the instances in the fleet](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/delete-fleet.html) in the *Amazon EC2 User Guide*.
Example 2: To delete an EC2 Fleet without terminating the associated instances
The following delete-fleets example deletes the specified EC2 Fleet without terminating the associated On-Demand Instances and Spot Instances.

```
aws ec2 delete-fleets \
    --fleet-ids {{fleet-12a34b55-67cd-8ef9-ba9b-9208dEXAMPLE}} \
    --no-terminate-instances
```
Output:

```
{
    "SuccessfulFleetDeletions": [
        {
            "CurrentFleetState": "deleted_running",
            "PreviousFleetState": "active",
            "FleetId": "fleet-12a34b55-67cd-8ef9-ba9b-9208dEXAMPLE"
        }
    ],
    "UnsuccessfulFleetDeletions": []
}
```
For more information, see [Delete an EC2 Fleet request and the instances in the fleet](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/delete-fleet.html) in the *Amazon EC2 User Guide*.
+  For API details, see [DeleteFleets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-fleets.html) in *AWS CLI Command Reference*.
