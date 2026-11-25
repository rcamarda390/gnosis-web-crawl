---
title: "VPC Lattice examples using AWS CLI: list-service-network-vpc-associations"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_vpc-lattice_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use VPC Lattice examples using AWS CLI: list-service-network-vpc-associations."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-vpc-lattice-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-vpc-lattice-code-examples-11.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-vpc-lattice-code-examples-13.md
---

# VPC Lattice examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_vpc-lattice_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VPC Lattice examples using AWS CLI: list-service-network-vpc-associations.

## list-service-network-vpc-associations

<a name="vpc-lattice_ListServiceNetworkVpcAssociations_cli_topic"></a>

The following code example shows how to use list-service-network-vpc-associations.

AWS CLI
To list VPC associations
The following list-service-network-vpc-associations example lists the VPC associations for the specified service network. The --query option scopes the output to the IDs of the VPC associations.

```
aws vpc-lattice list-service-network-vpc-associations \
    --service-network-identifier {{sn-080ec7dc93EXAMPLE}} \
    --query {{items[*].id}}
```
Output:

```
[
    "snva-0821fc8631EXAMPLE",
    "snva-0c5dcb60d6EXAMPLE"
]
```
For more information, see [Manage VPC associations](https://docs.aws.amazon.com/vpc-lattice/latest/ug/service-network-associations.html#service-network-vpc-associations) in the *Amazon VPC Lattice User Guide*.
+  For API details, see [ListServiceNetworkVpcAssociations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/vpc-lattice/list-service-network-vpc-associations.html) in *AWS CLI Command Reference*.

## list-service-network-vpc-endpoint-associations

<a name="vpc-lattice_ListServiceNetworkVpcEndpointAssociations_cli_topic"></a>

The following code example shows how to use list-service-network-vpc-endpoint-associations.

AWS CLI
To list the VPC endpoint associations
The following list-service-network-vpc-endpoint-associations example lists the VPC endpoints associated with the specific service network.

```
aws vpc-lattice list-service-network-vpc-endpoint-associations \
    --service-network-identifier {{sn-0808d1748faee0c1e}}
```
Output:

```
{
    "items": [
        {
            "createdAt": "2025-02-01T01:21:36.667000+00:00",
            "serviceNetworkArn": "arn:aws:vpc-lattice:us-west-2:123456789012:servicenetwork/sn-0808d1748faee0c1e",
            "state": "ACTIVE",
            "vpcEndpointId": "vpce-0cc199f605eaeace7",
            "vpcEndpointOwnerId": "123456789012"
        }
    ]
}
```
For more information, see [Manage the associations for a VPC Lattice service network](https://docs.aws.amazon.com/vpc-lattice/latest/ug/service-network-associations.html) in the *Amazon VPC Lattice User Guide*.
+  For API details, see [ListServiceNetworkVpcEndpointAssociations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/vpc-lattice/list-service-network-vpc-endpoint-associations.html) in *AWS CLI Command Reference*.

## list-service-networks

<a name="vpc-lattice_ListServiceNetworks_cli_topic"></a>

The following code example shows how to use list-service-networks.

AWS CLI
To list your service networks
The following list-service-networks example lists the service networks owned or shared with the calling account. The --query option scopes the results to the Amazon Resource Names (ARN) of the service networks.

```
aws vpc-lattice list-service-networks \
    --query {{items[*].arn}}
```
Output:

```
[
    "arn:aws:vpc-lattice:us-west-2:123456789012:servicenetwork/sn-080ec7dc93EXAMPLE",
    "arn:aws:vpc-lattice:us-west-2:123456789111:servicenetwork/sn-0ec4d436cfEXAMPLE"
]
```
For more information, see [Service networks](https://docs.aws.amazon.com/vpc-lattice/latest/ug/service-networks.html) in the *Amazon VPC Lattice User Guide*.
+  For API details, see [ListServiceNetworks](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/vpc-lattice/list-service-networks.html) in *AWS CLI Command Reference*.
