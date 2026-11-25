---
title: "Amazon EC2 examples using AWS CLI: get-ipam-pool-cidrs"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: get-ipam-pool-cidrs."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-242.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-244.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: get-ipam-pool-cidrs.

## get-ipam-pool-cidrs

<a name="ec2_GetIpamPoolCidrs_cli_topic"></a>

The following code example shows how to use get-ipam-pool-cidrs.

AWS CLI
To get the CIDRs provisioned to an IPAM pool
The following get-ipam-pool-cidrs example gets the CIDRs provisioned to an IPAM pool.
Linux command.

```
aws ec2 get-ipam-pool-cidrs \
    --ipam-pool-id {{ipam-pool-0533048da7d823723}} \
    --filters '{{Name=cidr,Values=10.*}}'
```
Windows command.

```
aws ec2 get-ipam-pool-cidrs {{^}}
    --ipam-pool-id {{ipam-pool-0533048da7d823723}} {{^}}
    --filters {{Name=cidr,Values=10.*}}
```
Output:

```
{
    "IpamPoolCidrs": [
        {
            "Cidr": "10.0.0.0/24",
            "State": "provisioned"
        }
    ]
}
```
For more information, see [Provision CIDRs to a pool](https://docs.aws.amazon.com/vpc/latest/ipam/prov-cidr-ipam.html) in the *Amazon VPC IPAM User Guide*.
+  For API details, see [GetIpamPoolCidrs](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/get-ipam-pool-cidrs.html) in *AWS CLI Command Reference*.

## get-ipam-resource-cidrs

<a name="ec2_GetIpamResourceCidrs_cli_topic"></a>

The following code example shows how to use get-ipam-resource-cidrs.

AWS CLI
To get the CIDRs allocated to a resource
The following get-ipam-resource-cidrs example gets the CIDRs allocated to a resource.
Linux command.

```
aws ec2 get-ipam-resource-cidrs \
    --ipam-scope-id {{ipam-scope-02fc38cd4c48e7d38}} \
    --filters {{Name=management-state,Values=unmanaged}}
```
Windows command.

```
aws ec2 get-ipam-resource-cidrs {{^}}
    --ipam-scope-id {{ipam-scope-02fc38cd4c48e7d38}} {{^}}
    --filters {{Name=management-state,Values=unmanaged}}
```
Output:

```
{
    "IpamResourceCidrs": [
        {
            "IpamId": "ipam-08440e7a3acde3908",
            "IpamScopeId": "ipam-scope-02fc38cd4c48e7d38",
            "ResourceRegion": "us-west-2",
            "ResourceOwnerId": "123456789012",
            "ResourceId": "vpc-621b8709",
            "ResourceName": "Default AWS VPC",
            "ResourceCidr": "172.33.0.0/16",
            "ResourceType": "vpc",
            "ResourceTags": [
                {
                    "Key": "Environment",
                    "Value": "Test"
                },
                {
                    "Key": "Name",
                    "Value": "Default AWS VPC"
                }
            ],
            "IpUsage": 0.0039,
            "ComplianceStatus": "unmanaged",
            "ManagementState": "unmanaged",
            "OverlapStatus": "nonoverlapping",
            "VpcId": "vpc-621b8709"
        }
    ]
}
```
For more information, see [Monitor CIDR usage by resource](https://docs.aws.amazon.com/vpc/latest/ipam/monitor-cidr-compliance-ipam.html) in the *Amazon VPC IPAM User Guide*.
+  For API details, see [GetIpamResourceCidrs](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/get-ipam-resource-cidrs.html) in *AWS CLI Command Reference*.
