---
title: "VPC Lattice examples using AWS CLI: list-resource-endpoint-associations"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_vpc-lattice_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use VPC Lattice examples using AWS CLI: list-resource-endpoint-associations."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-vpc-lattice-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-vpc-lattice-code-examples-10.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-vpc-lattice-code-examples-12.md
---

# VPC Lattice examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_vpc-lattice_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VPC Lattice examples using AWS CLI: list-resource-endpoint-associations.

## list-resource-endpoint-associations

<a name="vpc-lattice_ListResourceEndpointAssociations_cli_topic"></a>

The following code example shows how to use list-resource-endpoint-associations.

AWS CLI
To list the VPC endpoint associations
The following list-resource-endpoint-associations example lists the VPC endpoints associated with the specified resource configuration.

```
aws vpc-lattice list-resource-endpoint-associations \
    --resource-configuration-identifier {{rcfg-07129f3acded87625}}
```
Output:

```
{
    "items": [
        {
            "arn": "arn:aws:vpc-lattice:us-west-2:123456789012:resourceendpointassociation/rea-0956a7435baf89326",
            "createdAt": "2025-02-01T00:57:38.998000+00:00",
            "id": "rea-0956a7435baf89326",
            "resourceConfigurationArn": "arn:aws:vpc-lattice:us-west-2:123456789012:resourceconfiguration/rcfg-07129f3acded87625",
            "resourceConfigurationId": "rcfg-07129f3acded87625",
            "vpcEndpointId": "vpce-019b90d6f16d4f958",
            "vpcEndpointOwner": "123456789012"
        }
    ]
}
```
For more information, see [Manage associations for a VPC Lattice resource configuration](https://docs.aws.amazon.com/vpc-lattice/latest/ug/resource-configuration-associations.html) in the *Amazon VPC Lattice User Guide*.
+  For API details, see [ListResourceEndpointAssociations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/vpc-lattice/list-resource-endpoint-associations.html) in *AWS CLI Command Reference*.

## list-resource-gateways

<a name="vpc-lattice_ListResourceGateways_cli_topic"></a>

The following code example shows how to use list-resource-gateways.

AWS CLI
To list your resource gateways
The following list-resource-gateways example lists your resource gateways.

```
aws vpc-lattice list-resource-gateways
```
Output:

```
{
    "items": [
        {
            "arn": "arn:aws:vpc-lattice:us-west-2:123456789012:resourcegateway/rgw-0bba03f3d56060135",
            "createdAt": "2025-02-01T00:57:33.241000+00:00",
            "id": "rgw-0bba03f3d56060135",
            "ipAddressType": "IPV4",
            "lastUpdatedAt": "2025-02-01T00:57:44.351000+00:00",
            "name": "my-resource-gateway",
            "securityGroupIds": [
                "sg-087ffd596c5fe962c"
            ],
            "status": "ACTIVE",
            "subnetIds": [
                "subnet-08e8943905b63a683"
            ],
            "vpcIdentifier": "vpc-0bf4c2739bc05a694"
        }
    ]
}
```
For more information, see [Resource gateways in VPC Lattice](https://docs.aws.amazon.com/vpc-lattice/latest/ug/resource-gateway.html) in the *Amazon VPC Lattice User Guide*.
+  For API details, see [ListResourceGateways](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/vpc-lattice/list-resource-gateways.html) in *AWS CLI Command Reference*.

## list-service-network-service-associations

<a name="vpc-lattice_ListServiceNetworkServiceAssociations_cli_topic"></a>

The following code example shows how to use list-service-network-service-associations.

AWS CLI
To list service associations
The following list-service-network-service-associations example lists the service associations for the specified service network. The --query option scopes the output to the IDs of the service associations.

```
aws vpc-lattice list-service-network-service-associations \
    --service-network-identifier {{sn-080ec7dc93EXAMPLE}} \
    --query {{items[*].id}}
```
Output:

```
[
    "snsa-031fabb4d8EXAMPLE",
    "snsa-0e16955a8cEXAMPLE"
]
```
For more information, see [Manage service associations](https://docs.aws.amazon.com/vpc-lattice/latest/ug/service-network-associations.html#service-network-service-associations) in the *Amazon VPC Lattice User Guide*.
+  For API details, see [ListServiceNetworkServiceAssociations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/vpc-lattice/list-service-network-service-associations.html) in *AWS CLI Command Reference*.
