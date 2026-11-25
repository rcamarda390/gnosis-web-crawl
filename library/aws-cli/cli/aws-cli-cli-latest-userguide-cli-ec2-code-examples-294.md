---
title: "Amazon EC2 examples using AWS CLI: release-address"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: release-address."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-293.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-295.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: release-address.

## release-address

<a name="ec2_ReleaseAddress_cli_topic"></a>

The following code example shows how to use release-address.

AWS CLI
Example 1: To release an Elastic IP address for EC2-Classic
The following release-address example releases an Elastic IP address for use with instances in EC2-Classic.

```
aws ec2 release-address \
    --public-ip {{198.51.100.0}}
```
This command produces no output.
For more information, see [Release an Elastic IP address](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-instance-addressing-eips-releasing.html) in the *Amazon EC2 User Guide*.
Example 2: To release an Elastic IP address for EC2-VPC
The following release-address example releases an Elastic IP address for use with instances in a VPC.

```
aws ec2 release-address \
    --allocation-id {{eipalloc-64d5890a}}
```
This command produces no output.
For more information, see [Release an Elastic IP address](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-instance-addressing-eips-releasing.html) in the *Amazon EC2 User Guide*.
+  For API details, see [ReleaseAddress](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/release-address.html) in *AWS CLI Command Reference*.

## release-hosts

<a name="ec2_ReleaseHosts_cli_topic"></a>

The following code example shows how to use release-hosts.

AWS CLI
To release a Dedicated host from your account
The following release-hosts example releases a Dedicated host from your account. Instances that are on the host must be stopped or terminated before the host can be released.

```
aws ec2 release-hosts \
    --host-ids=h-0029d6e3cacf1b3da
```
Output:

```
{
    "Successful":  [
        "h-0029d6e3cacf1b3da"
    ],
    "Unsuccessful": []
}
```
For more information, see [Release an Amazon EC2 Dedicated Host](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/dedicated-hosts-releasing.html) in the *Amazon EC2 User Guide*.
+  For API details, see [ReleaseHosts](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/release-hosts.html) in *AWS CLI Command Reference*.

## release-ipam-pool-allocation

<a name="ec2_ReleaseIpamPoolAllocation_cli_topic"></a>

The following code example shows how to use release-ipam-pool-allocation.

AWS CLI
To release an IPAM pool allocation
The following release-ipam-pool-allocation example releases an IPAM pool allocation. In this example, you're an IPAM delegated admin who tried to delete an IPAM pool but received an error that you cannot delete the pool while the pool has allocations. You are using this command to release a pool allocation.
Note the following:
You can only use this command for custom allocations. To remove an allocation for a resource without deleting the resource, set its monitored state to false using [modify-ipam-resource-cidr](https://docs.aws.amazon.com/cli/latest/reference/ec2/modify-ipam-resource-cidr.html).To complete this request, you'll need the IPAM pool ID, which you can get with [describe-ipam-pools](https://docs.aws.amazon.com/cli/latest/reference/ec2/describe-ipam-pools.html). You'll also need the allocation ID, which you can get with [get-ipam-pool-allocations](https://docs.aws.amazon.com/cli/latest/reference/ec2/get-ipam-pool-allocations.html).If you do not want to remove allocations one by one, you can use the --cascade option when you delete an IPAM pool to automatically release any allocations in the pool before deleting it.There are a number of prerequisites before running this command. For more information, see [Release an allocation](https://docs.aws.amazon.com/vpc/latest/ipam/release-alloc-ipam.html) in the *Amazon VPC IPAM User Guide*.The --region in which you run this command must be the locale of the IPAM pool where the allocation is.
To release the allocation, run the following command.

```
aws ec2 release-ipam-pool-allocation \
    --ipam-pool-id {{ipam-pool-07bdd12d7c94e4693}} \
    --cidr {{10.0.0.0/23}} \
    --ipam-pool-allocation-id {{ipam-pool-alloc-0e66a1f730da54791b99465b79e7d1e89}} \
    --region {{us-west-2}}
```
Output:
