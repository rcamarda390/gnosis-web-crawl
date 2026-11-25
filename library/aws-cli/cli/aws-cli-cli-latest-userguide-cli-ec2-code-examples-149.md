---
title: "Amazon EC2 examples using AWS CLI: describe-ipam-pool-allocations"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: describe-ipam-pool-allocations."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-148.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-150.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: describe-ipam-pool-allocations.

## describe-ipam-pool-allocations

<a name="ec2_DescribeIpamPoolAllocations_cli_topic"></a>

The following code example shows how to use describe-ipam-pool-allocations.

AWS CLI
Example 1: To describe all your IPAM pool allocations
The following describe-ipam-pool-allocations example describes all IPAM pool allocations owned by you.
For Linux, use the following command.

```
aws ec2 describe-ipam-pool-allocations
```
For Windows, use the following command.

```
aws ec2 describe-ipam-pool-allocations
```
Output:

```
{
    "IpamPoolAllocations": [
        {
            "Cidr": "10.0.0.0/24",
            "IpamPoolAllocationId": "ipam-pool-alloc-018ecc28043b54ba38e2cd99943cebfbd",
            "Description": "Engineering team allocation",
            "ResourceType": "custom",
            "ResourceOwner": "123456789012",
            "Tags": []
        },
        {
            "Cidr": "10.0.1.0/24",
            "IpamPoolAllocationId": "ipam-pool-alloc-0e6186d73999e47389266a5d6991e6220",
            "ResourceType": "custom",
            "ResourceOwner": "123456789012",
            "Tags": []
        }
    ]
}
```
Example 2: To describe a specific IPAM pool allocation
The following describe-ipam-pool-allocations example describes a specific IPAM pool allocation by its ID.
For Linux, use the following command.

```
aws ec2 describe-ipam-pool-allocations \
    --ipam-pool-allocation-ids {{ipam-pool-alloc-018ecc28043b54ba38e2cd99943cebfbd}}
```
For Windows, use the following command.

```
aws ec2 describe-ipam-pool-allocations {{^}}
    --ipam-pool-allocation-ids {{ipam-pool-alloc-018ecc28043b54ba38e2cd99943cebfbd}}
```
Output:

## describe-ipam-pool-allocations (cont. 1)

```
{
    "IpamPoolAllocations": [
        {
            "Cidr": "10.0.0.0/24",
            "IpamPoolAllocationId": "ipam-pool-alloc-018ecc28043b54ba38e2cd99943cebfbd",
            "Description": "Engineering team allocation",
            "ResourceType": "custom",
            "ResourceOwner": "123456789012",
            "Tags": []
        }
    ]
}
```
For more information, see [View allocations for a pool](https://docs.aws.amazon.com/vpc/latest/ipam/view-alloc-ipam.html) in the *Amazon VPC IPAM User Guide*.
+  For API details, see [DescribeIpamPoolAllocations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-ipam-pool-allocations.html) in *AWS CLI Command Reference*.

## describe-ipam-pools

<a name="ec2_DescribeIpamPools_cli_topic"></a>

The following code example shows how to use describe-ipam-pools.

AWS CLI
To view the details for an IPAM pool
The following describe-ipam-pools example shows the details for pools.
For Linux, use the following command.

```
aws ec2 describe-ipam-pools \
    --filters {{Name=owner-id,Values=123456789012}} {{Name=ipam-scope-id,Values=ipam-scope-02fc38cd4c48e7d38}}
```
For Windows, use the following command.

```
aws ec2 describe-ipam-pools {{^}}
    --filters {{Name=owner-id,Values=123456789012}} {{Name=ipam-scope-id,Values=ipam-scope-02fc38cd4c48e7d38}}
```
Output:
