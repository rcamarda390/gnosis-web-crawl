---
title: "Amazon EC2 examples using AWS CLI: modify-ipam-resource-cidr"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: modify-ipam-resource-cidr."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-268.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-270.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: modify-ipam-resource-cidr.

## modify-ipam-resource-cidr

<a name="ec2_ModifyIpamResourceCidr_cli_topic"></a>

The following code example shows how to use modify-ipam-resource-cidr.

AWS CLI
To modify the CIDR allocated to a resource
The following modify-ipam-resource-cidr example modifies a resource CIDR.
For Linux, use the following command.

```
aws ec2 modify-ipam-resource-cidr \
    --current-ipam-scope-id {{ipam-scope-02fc38cd4c48e7d38}} \
    --destination-ipam-scope-id {{ipam-scope-0da34c61fd189a141}} \
    --resource-id {{vpc-010e1791024eb0af9}} \
    --resource-cidr {{10.0.1.0/24}} \
    --resource-region {{us-west-2}} \
    --monitored
```
For Windows, use the following command.

```
aws ec2 modify-ipam-resource-cidr {{^}}
    --current-ipam-scope-id {{ipam-scope-02fc38cd4c48e7d38}} {{^}}
    --destination-ipam-scope-id {{ipam-scope-0da34c61fd189a141}} {{^}}
    --resource-id {{vpc-010e1791024eb0af9}} {{^}}
    --resource-cidr {{10.0.1.0/24}} {{^}}
    --resource-region {{us-west-2}} {{^}}
    --monitored
```
Output:

## modify-ipam-resource-cidr (cont. 1)

```
{
    "IpamResourceCidr": {
        "IpamId": "ipam-08440e7a3acde3908",
        "IpamScopeId": "ipam-scope-0da34c61fd189a141",
        "IpamPoolId": "ipam-pool-0533048da7d823723",
        "ResourceRegion": "us-west-2",
        "ResourceOwnerId": "123456789012",
        "ResourceId": "vpc-010e1791024eb0af9",
        "ResourceCidr": "10.0.1.0/24",
        "ResourceType": "vpc",
        "ResourceTags": [
            {
                "Key": "Environment",
                "Value": "Preprod"
            },
            {
                "Key": "Owner",
                "Value": "Build Team"
            }
        ],
        "IpUsage": 0.0,
        "ComplianceStatus": "noncompliant",
        "ManagementState": "managed",
        "OverlapStatus": "overlapping",
        "VpcId": "vpc-010e1791024eb0af9"
    }
}
```
For more information on moving resources, see [Move resource CIDRs between scopes](https://docs.aws.amazon.com/vpc/latest/ipam/move-resource-ipam.html) in the *Amazon VPC IPAM User Guide*.
For more information on changing monitoring states, see [Change the monitoring state of resource CIDRs](https://docs.aws.amazon.com/vpc/latest/ipam/change-monitoring-state-ipam.html) in the *Amazon VPC IPAM User Guide*.
+  For API details, see [ModifyIpamResourceCidr](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-ipam-resource-cidr.html) in *AWS CLI Command Reference*.

## modify-ipam-resource-discovery

<a name="ec2_ModifyIpamResourceDiscovery_cli_topic"></a>

The following code example shows how to use modify-ipam-resource-discovery.

AWS CLI
To modify the operating regions of a resource discovery
The following modify-ipam-resource-discovery example modifies the operating regions of a non-default resource discovery in your AWS account. In this example, you're an IPAM delegated admin.
To complete this request:
You cannot modify a default resource discovery and you must be the owner of the resource discovery.You need the resource discovery ID, which you can get with [describe-ipam-resource-discoveries](https://docs.aws.amazon.com/cli/latest/reference/ec2/describe-ipam-resource-discoveries.html).
The command adds the us-west-1 operating Region and removes the us-east-2 operating Region.

```
aws ec2 modify-ipam-resource-discovery \
    --ipam-resource-discovery-id {{ipam-res-disco-0f4ef577a9f37a162}} \
    --add-operating-regions RegionName='us-west-1' \
    --remove-operating-regions RegionName='us-east-2'
```
Output:
