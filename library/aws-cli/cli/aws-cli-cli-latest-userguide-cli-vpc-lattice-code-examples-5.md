---
title: "VPC Lattice examples using AWS CLI: delete-resource-configuration"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_vpc-lattice_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use VPC Lattice examples using AWS CLI: delete-resource-configuration."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-vpc-lattice-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-vpc-lattice-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-vpc-lattice-code-examples-6.md
---

# VPC Lattice examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_vpc-lattice_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VPC Lattice examples using AWS CLI: delete-resource-configuration.

## delete-resource-configuration

<a name="vpc-lattice_DeleteResourceConfiguration_cli_topic"></a>

The following code example shows how to use delete-resource-configuration.

AWS CLI
To delete a resource configuration
The following delete-resource-configuration example deletes the specified resource configuration.

```
aws vpc-lattice delete-resource-configuration \
    --resource-configuration-identifier {{rcfg-07129f3acded87625}}
```
This command produces no output.
For more information, see [Resource gateways in VPC Lattice](https://docs.aws.amazon.com/vpc-lattice/latest/ug/resource-configuration.html) in the *Amazon VPC Lattice User Guide*.
+  For API details, see [DeleteResourceConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/vpc-lattice/delete-resource-configuration.html) in *AWS CLI Command Reference*.

## delete-resource-gateway

<a name="vpc-lattice_DeleteResourceGateway_cli_topic"></a>

The following code example shows how to use delete-resource-gateway.

AWS CLI
To delete a resource gateway
The following delete-resource-gateway example deletes the specified resource gateway.

```
aws vpc-lattice delete-resource-gateway \
    --resource-gateway-identifier {{rgw-0bba03f3d56060135}}
```
Output:

```
{
    "arn": "arn:aws:vpc-lattice:us-west-2:123456789012:resourcegateway/rgw-0bba03f3d56060135",
    "id": "rgw-0bba03f3d56060135",
    "name": "my-resource-gateway",
    "status": "DELETE_IN_PROGRESS"
}
```
For more information, see [Resource gateways in VPC Lattice](https://docs.aws.amazon.com/vpc-lattice/latest/ug/resource-gateway.html) in the *Amazon VPC Lattice User Guide*.
+  For API details, see [DeleteResourceGateway](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/vpc-lattice/delete-resource-gateway.html) in *AWS CLI Command Reference*.

## delete-service-network-service-association

<a name="vpc-lattice_DeleteServiceNetworkServiceAssociation_cli_topic"></a>

The following code example shows how to use delete-service-network-service-association.

AWS CLI
To delete a service association
The following delete-service-network-service-association example disassociates the specified service association.

```
aws vpc-lattice delete-service-network-service-association \
    --service-network-service-association-identifier {{snsa-031fabb4d8EXAMPLE}}
```
Output:

```
{
    "arn": "arn:aws:vpc-lattice:us-west-2:123456789012:servicenetworkserviceassociation/snsa-031fabb4d8EXAMPLE",
    "id": "snsa-031fabb4d8EXAMPLE",
    "status": "DELETE_IN_PROGRESS"
}
```
For more information, see [Manage service associations](https://docs.aws.amazon.com/vpc-lattice/latest/ug/service-network-associations.html#service-network-service-associations) in the *Amazon VPC Lattice User Guide*.
+  For API details, see [DeleteServiceNetworkServiceAssociation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/vpc-lattice/delete-service-network-service-association.html) in *AWS CLI Command Reference*.

## delete-service-network-vpc-association

<a name="vpc-lattice_DeleteServiceNetworkVpcAssociation_cli_topic"></a>

The following code example shows how to use delete-service-network-vpc-association.

AWS CLI
To delete a VPC association
The following delete-service-network-vpc-association example disassociates the specified VPC association.

```
aws vpc-lattice delete-service-network-vpc-association \
    --service-network-vpc-association-identifier {{snva-0821fc8631EXAMPLE}}
```
Output:

```
{
    "arn": "arn:aws:vpc-lattice:us-west-2:123456789012:servicenetworkvpcassociation/snva-0821fc8631EXAMPLE",
    "id": "snva-0821fc8631EXAMPLE",
    "status": "DELETE_IN_PROGRESS"
}
```
For more information, see [Manage VPC associations](https://docs.aws.amazon.com/vpc-lattice/latest/ug/service-network-associations.html#service-network-vpc-associations) in the *Amazon VPC Lattice User Guide*.
+  For API details, see [DeleteServiceNetworkVpcAssociation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/vpc-lattice/delete-service-network-vpc-association.html) in *AWS CLI Command Reference*.
