---
title: "Amazon EC2 examples using AWS CLI: delete-vpc-endpoint-service-configurations"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: delete-vpc-endpoint-service-configurations."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-96.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-98.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: delete-vpc-endpoint-service-configurations.

## delete-vpc-endpoint-service-configurations

<a name="ec2_DeleteVpcEndpointServiceConfigurations_cli_topic"></a>

The following code example shows how to use delete-vpc-endpoint-service-configurations.

AWS CLI
To delete an endpoint service configuration
The following delete-vpc-endpoint-service-configurations example deletes the specified endpoint service configuration.

```
aws ec2 delete-vpc-endpoint-service-configurations \
    --service-ids {{vpce-svc-03d5ebb7d9579a2b3}}
```
Output:

```
{
    "Unsuccessful": []
}
```
For more information, see [Delete an endpoint service](https://docs.aws.amazon.com/vpc/latest/privatelink/delete-endpoint-service.html) in the *AWS PrivateLink User Guide*.
+  For API details, see [DeleteVpcEndpointServiceConfigurations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-vpc-endpoint-service-configurations.html) in *AWS CLI Command Reference*.

## delete-vpc-endpoints

<a name="ec2_DeleteVpcEndpoints_cli_topic"></a>

The following code example shows how to use delete-vpc-endpoints.

AWS CLI
To delete an endpoint
The following delete-vpc-endpoints example deletes endpoints vpce-aa22bb33 and vpce-1a2b3c4d. If the command is partially successful or unsuccessful, a list of unsuccessful items is returned. If the command succeeds, the returned list is empty.

```
aws ec2 delete-vpc-endpoints \
    --vpc-endpoint-ids {{vpce-aa22bb33}} {{vpce-1a2b3c4d}}
```
Output:

```
{
    "Unsuccessful": []
}
```
For more information, see [Delete an interface endpoint](https://docs.aws.amazon.com/vpc/latest/privatelink/delete-interface-endpoint.html) in the *AWS PrivateLink User Guide*.
+  For API details, see [DeleteVpcEndpoints](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-vpc-endpoints.html) in *AWS CLI Command Reference*.

## delete-vpc-peering-connection

<a name="ec2_DeleteVpcPeeringConnection_cli_topic"></a>

The following code example shows how to use delete-vpc-peering-connection.

AWS CLI
To delete a VPC peering connection
The following delete-vpc-peering-connection example deletes the specified VPC peering connection.

```
aws ec2 delete-vpc-peering-connection \
    --vpc-peering-connection-id {{pcx-1a2b3c4d}}
```
Output:

```
{
    "Return": true
}
```
For more information, see [Delete a VPC peering connection](https://docs.aws.amazon.com/vpc/latest/peering/delete-vpc-peering-connection.html) in the *Amazon VPC Peering Guide*.
+  For API details, see [DeleteVpcPeeringConnection](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-vpc-peering-connection.html) in *AWS CLI Command Reference*.

## delete-vpc

<a name="ec2_DeleteVpc_cli_topic"></a>

The following code example shows how to use delete-vpc.

AWS CLI
To delete a VPC
The following delete-vpc example deletes the specified VPC.

```
aws ec2 delete-vpc \
    --vpc-id {{vpc-a01106c2}}
```
This command produces no output.
For more information, see [Delete your VPC](https://docs.aws.amazon.com/vpc/latest/userguide/delete-vpc.html) in the *Amazon VPC User Guide*.
+  For API details, see [DeleteVpc](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-vpc.html) in *AWS CLI Command Reference*.

## delete-vpn-connection-route

<a name="ec2_DeleteVpnConnectionRoute_cli_topic"></a>

The following code example shows how to use delete-vpn-connection-route.

AWS CLI
To delete a static route from a VPN connection
The following delete-vpn-connection-route example deletes the specified static route from the specified VPN connection.

```
aws ec2 delete-vpn-connection-route \
    --vpn-connection-id {{vpn-40f41529}} \
    --destination-cidr-block {{11.12.0.0/16}}
```
This command produces no output.
For more information, see [AWS Site-to-Site VPN routing options](https://docs.aws.amazon.com/vpn/latest/s2svpn/VPNRoutingTypes.html) in the *AWS Site-to-Site VPN User Guide*.
+  For API details, see [DeleteVpnConnectionRoute](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-vpn-connection-route.html) in *AWS CLI Command Reference*.
