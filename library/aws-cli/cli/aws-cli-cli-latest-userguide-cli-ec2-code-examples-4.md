---
title: "Amazon EC2 examples using AWS CLI: allocate-address (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: allocate-address (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-5.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: allocate-address (cont. 1).

## allocate-address (cont. 1)

```
{
    "AllocationId": "eipalloc-02463d08ceEXAMPLE",
    "NetworkBorderGroup": "us-west-2",
    "CustomerOwnedIp": "18.218.95.81",
    "CustomerOwnedIpv4Pool": "ipv4pool-ec2-1234567890abcdef0",
    "Domain": "vpc"
}
```
For more information, see [Elastic IP addresses](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/elastic-ip-addresses-eip.html) in the *Amazon EC2 User Guide*.
Example 4: To allocate an Elastic IP address from an IPAM pool
The following allocate-address example allocates a specific /32 Elastic IP address from an Amazon VPC IP Address Manager (IPAM) pool.

```
aws ec2 allocate-address \
    --ipam-pool-id {{ipam-pool-1234567890abcdef0}} \
    --address {{192.0.2.0}}
```
Output:

```
{
    "PublicIp": "192.0.2.0",
    "AllocationId": "eipalloc-abcdef01234567890",
    "PublicIpv4Pool": "ipam-pool-1234567890abcdef0",
    "NetworkBorderGroup": "us-west-2",
    "Domain": "vpc"
}
```
For more information, see [Allocate sequential Elastic IP addresses from an IPAM pool](https://docs.aws.amazon.com/vpc/latest/ipam/tutorials-eip-pool.html) in the *Amazon VPC IPAM User Guide*.
+  For API details, see [AllocateAddress](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/allocate-address.html) in *AWS CLI Command Reference*.

## allocate-hosts

<a name="ec2_AllocateHosts_cli_topic"></a>

The following code example shows how to use allocate-hosts.

AWS CLI
Example 1: To allocate a Dedicated Host
The following allocate-hosts example allocates a single Dedicated Host in the us-west-2a Availability Zone, onto which you can launch m5.large instances. By default, the Dedicated Host accepts only target instance launches, and does not support host recovery.

```
aws ec2 allocate-hosts \
    --instance-type {{m5.large}} \
    --availability-zone {{us-west-2a}} \
    --quantity {{1}}
```
Output:

```
{
    "HostIds": [
        "h-07879acf49EXAMPLE"
    ]
}
```
Example 2: To allocate a Dedicated Host with auto-placement and host recovery enabled
The following allocate-hosts example allocates a single Dedicated Host in the us-west-2a Availability Zone with auto-placement and host recovery enabled.

```
aws ec2 allocate-hosts \
    --instance-type {{m5.large}} \
    --availability-zone {{us-west-2a}} \
    --auto-placement {{on}} \
    --host-recovery {{on}} \
    --quantity {{1}}
```
Output:

```
{
    "HostIds": [
        "h-07879acf49EXAMPLE"
    ]
}
```
Example 3: To allocate a Dedicated Host with tags
The following allocate-hosts example allocates a single Dedicated Host and applies a tag with a key named purpose and a value of production.

```
aws ec2 allocate-hosts \
    --instance-type {{m5.large}} \
    --availability-zone {{us-west-2a}} \
    --quantity {{1}} \
    --tag-specifications '{{ResourceType=dedicated-host,Tags={Key=purpose,Value=production}}}'
```
Output:

```
{
    "HostIds": [
        "h-07879acf49EXAMPLE"
    ]
}
```
For more information, see [Allocate a Dedicated Host](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/dedicated-hosts-allocating.html) in the *Amazon EC2 User Guide*.
+  For API details, see [AllocateHosts](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/allocate-hosts.html) in *AWS CLI Command Reference*.
