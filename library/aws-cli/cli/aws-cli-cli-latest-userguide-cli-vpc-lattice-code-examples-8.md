---
title: "VPC Lattice examples using AWS CLI: get-resource-gateway"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_vpc-lattice_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use VPC Lattice examples using AWS CLI: get-resource-gateway."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-vpc-lattice-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-vpc-lattice-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-vpc-lattice-code-examples-9.md
---

# VPC Lattice examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_vpc-lattice_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VPC Lattice examples using AWS CLI: get-resource-gateway.

## get-resource-gateway

<a name="vpc-lattice_GetResourceGateway_cli_topic"></a>

The following code example shows how to use get-resource-gateway.

AWS CLI
To get information about a resource gateway
The following get-resource-gateway example gets information about the specified resource gateway.

```
aws vpc-lattice get-resource-gateway \
    --resource-gateway-identifier {{rgw-0bba03f3d56060135}}
```
Output:

```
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
    "vpcId": "vpc-0bf4c2739bc05a694"
}
```
For more information, see [Resource gateways in VPC Lattice](https://docs.aws.amazon.com/vpc-lattice/latest/ug/resource-gateway.html) in the *Amazon VPC Lattice User Guide*.
+  For API details, see [GetResourceGateway](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/vpc-lattice/get-resource-gateway.html) in *AWS CLI Command Reference*.

## get-service-network-service-association

<a name="vpc-lattice_GetServiceNetworkServiceAssociation_cli_topic"></a>

The following code example shows how to use get-service-network-service-association.

AWS CLI
To get information about a service association
The following get-service-network-service-association example gets information about the specified service association.

```
aws vpc-lattice get-service-network-service-association \
    --service-network-service-association-identifier {{snsa-031fabb4d8EXAMPLE}}
```
Output:

```
{
    "arn": "arn:aws:vpc-lattice:us-west-2:123456789012:servicenetworkserviceassociation/snsa-031fabb4d8EXAMPLE",
    "createdAt": "2023-05-05T21:48:16.076Z",
    "createdBy": "123456789012",
    "dnsEntry": {
        "domainName": "my-lattice-service-0285b53b2eEXAMPLE.7d67968.vpc-lattice-svcs.us-west-2.on.aws",
        "hostedZoneId": "Z09127221KTH2CEXAMPLE"
    },
    "id": "snsa-031fabb4d8EXAMPLE",
    "serviceArn": "arn:aws:vpc-lattice:us-west-2:123456789012:service/svc-0285b53b2eEXAMPLE",
    "serviceId": "svc-0285b53b2eEXAMPLE",
    "serviceName": "my-lattice-service",
    "serviceNetworkArn": "arn:aws:vpc-lattice:us-west-2:123456789012:servicenetwork/sn-080ec7dc93EXAMPLE",
    "serviceNetworkId": "sn-080ec7dc93EXAMPLE",
    "serviceNetworkName": "my-service-network",
    "status": "ACTIVE"
}
```
For more information, see [Manage service associations](https://docs.aws.amazon.com/vpc-lattice/latest/ug/service-network-associations.html#service-network-service-associations) in the *Amazon VPC Lattice User Guide*.
+  For API details, see [GetServiceNetworkServiceAssociation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/vpc-lattice/get-service-network-service-association.html) in *AWS CLI Command Reference*.
