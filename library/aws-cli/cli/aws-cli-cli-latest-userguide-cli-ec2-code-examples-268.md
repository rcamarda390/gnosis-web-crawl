---
title: "Amazon EC2 examples using AWS CLI: modify-ipam-pool-allocation"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: modify-ipam-pool-allocation."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-267.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-269.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: modify-ipam-pool-allocation.

## modify-ipam-pool-allocation

<a name="ec2_ModifyIpamPoolAllocation_cli_topic"></a>

The following code example shows how to use modify-ipam-pool-allocation.

AWS CLI
To modify an IPAM pool allocation
The following modify-ipam-pool-allocation example modifies the description of an IPAM pool allocation.
For Linux, use the following command.

```
aws ec2 modify-ipam-pool-allocation \
    --ipam-pool-allocation-id {{ipam-pool-alloc-018ecc28043b54ba38e2cd99943cebfbd}} \
    --description {{"Engineering team  us-west-2 allocation"}}
```
For Windows, use the following command.

```
aws ec2 modify-ipam-pool-allocation {{^}}
    --ipam-pool-allocation-id {{ipam-pool-alloc-018ecc28043b54ba38e2cd99943cebfbd}} {{^}}
    --description {{"Engineering team  us-west-2 allocation"}}
```
Output:

```
{
    "IpamPoolAllocation": {
        "Cidr": "10.0.0.0/24",
        "IpamPoolAllocationId": "ipam-pool-alloc-018ecc28043b54ba38e2cd99943cebfbd",
        "Description": "Engineering team  us-west-2 allocation",
        "ResourceType": "custom",
        "ResourceOwner": "123456789012"
    }
}
```
For more information, see [Modify an IPAM pool allocation](https://docs.aws.amazon.com/vpc/latest/ipam/modify-alloc-ipam.html) in the *Amazon VPC IPAM User Guide*.
+  For API details, see [ModifyIpamPoolAllocation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-ipam-pool-allocation.html) in *AWS CLI Command Reference*.

## modify-ipam-pool

<a name="ec2_ModifyIpamPool_cli_topic"></a>

The following code example shows how to use modify-ipam-pool.

AWS CLI
To modify an IPAM pool
The following modify-ipam-pool example modifies an IPAM pool.
For Linux, use the following command.

```
aws ec2 modify-ipam-pool \
    --ipam-pool-id {{ipam-pool-0533048da7d823723}} \
    --add-allocation-resource-tags {{"Key=Owner,Value=Build Team"}} \
    --clear-allocation-default-netmask-length \
    --allocation-min-netmask-length {{14}}
```
For Windows, use the following command.

```
aws ec2 modify-ipam-pool {{^}}
    --ipam-pool-id {{ipam-pool-0533048da7d823723}} {{^}}
    --add-allocation-resource-tags {{"Key=Owner,Value=Build Team"}} {{^}}
    --clear-allocation-default-netmask-length {{^}}
    --allocation-min-netmask-length {{14}}
```
Output:

## modify-ipam-pool (cont. 1)

```
{
    "IpamPool": {
        "OwnerId": "123456789012",
        "IpamPoolId": "ipam-pool-0533048da7d823723",
        "IpamPoolArn": "arn:aws:ec2::123456789012:ipam-pool/ipam-pool-0533048da7d823723",
        "IpamScopeArn": "arn:aws:ec2::123456789012:ipam-scope/ipam-scope-02fc38cd4c48e7d38",
        "IpamScopeType": "private",
        "IpamArn": "arn:aws:ec2::123456789012:ipam/ipam-08440e7a3acde3908",
        "IpamRegion": "us-west-2",
        "Locale": "None",
        "PoolDepth": 1,
        "State": "modify-complete",
        "AutoImport": true,
        "AddressFamily": "ipv4",
        "AllocationMinNetmaskLength": 14,
        "AllocationMaxNetmaskLength": 26,
        "AllocationResourceTags": [
            {
                "Key": "Environment",
                "Value": "Preprod"
            },
            {
                "Key": "Owner",
                "Value": "Build Team"
            }
        ]
    }
}
```
For more information, see [Edit a pool](https://docs.aws.amazon.com/vpc/latest/ipam/mod-pool-ipam.html) in the *Amazon VPC IPAM User Guide*.
+  For API details, see [ModifyIpamPool](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-ipam-pool.html) in *AWS CLI Command Reference*.
