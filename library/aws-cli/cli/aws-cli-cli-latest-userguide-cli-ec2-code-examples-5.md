---
title: "Amazon EC2 examples using AWS CLI: allocate-ipam-pool-cidr"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: allocate-ipam-pool-cidr."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-6.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: allocate-ipam-pool-cidr.

## allocate-ipam-pool-cidr

<a name="ec2_AllocateIpamPoolCidr_cli_topic"></a>

The following code example shows how to use allocate-ipam-pool-cidr.

AWS CLI
To allocate a CIDR from an IPAM pool
The following allocate-ipam-pool-cidr example allocates a CIDR from an IPAM pool.
For Linux, use the following command.

```
aws ec2 allocate-ipam-pool-cidr \
    --ipam-pool-id {{ipam-pool-0533048da7d823723}} \
    --netmask-length {{24}}
```
For Windows, use the following command.

```
aws ec2 allocate-ipam-pool-cidr {{^}}
    --ipam-pool-id {{ipam-pool-0533048da7d823723}} {{^}}
    --netmask-length {{24}}
```
Output:

```
{
    "IpamPoolAllocation": {
        "Cidr": "10.0.0.0/24",
        "IpamPoolAllocationId": "ipam-pool-alloc-018ecc28043b54ba38e2cd99943cebfbd",
        "ResourceType": "custom",
        "ResourceOwner": "123456789012"
    }
}
```
For more information, see [Manually allocate a CIDR to a pool to reserve IP address space](https://docs.aws.amazon.com/vpc/latest/ipam/manually-allocate-ipam.html) in the *Amazon VPC IPAM User Guide*.
+  For API details, see [AllocateIpamPoolCidr](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/allocate-ipam-pool-cidr.html) in *AWS CLI Command Reference*.

## apply-security-groups-to-client-vpn-target-network

<a name="ec2_ApplySecurityGroupsToClientVpnTargetNetwork_cli_topic"></a>

The following code example shows how to use apply-security-groups-to-client-vpn-target-network.

AWS CLI
To apply security groups to a target network for a Client VPN endpoint
The following apply-security-groups-to-client-vpn-target-network example applies security group sg-01f6e627a89f4db32 to the association between the specified target network and Client VPN endpoint.

```
aws ec2 apply-security-groups-to-client-vpn-target-network \
    --security-group-ids {{sg-01f6e627a89f4db32}} \
    --vpc-id {{vpc-0e2110c2f324332e0}} \
    --client-vpn-endpoint-id {{cvpn-endpoint-123456789012abcde}}
```
Output:

```
{
    "SecurityGroupIds": [
        "sg-01f6e627a89f4db32"
    ]
}
```
For more information, see [Target Networks](https://docs.aws.amazon.com/vpn/latest/clientvpn-admin/cvpn-working-target.html) in the *AWS Client VPN Administrator Guide*.
+  For API details, see [ApplySecurityGroupsToClientVpnTargetNetwork](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/apply-security-groups-to-client-vpn-target-network.html) in *AWS CLI Command Reference*.
