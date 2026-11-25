---
title: "Amazon EC2 examples using AWS CLI: delete-ipam-pool"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: delete-ipam-pool."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-80.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-82.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: delete-ipam-pool.

## delete-ipam-pool

<a name="ec2_DeleteIpamPool_cli_topic"></a>

The following code example shows how to use delete-ipam-pool.

AWS CLI
To delete an IPAM pool
The following delete-ipam-pool example deletes an IPAM pool in your AWS account. In this example, you're an IPAM delegated admin who wants to delete an IPAM pool that you no longer need, but the pool has a CIDR provisioned to it. You cannot delete a pool if it has CIDRs provisioned to it unless you use the --cascade option, so you'll use --cascade.
To complete this request:
You'll need the IPAM pool ID which you can get with [describe-ipam-pools](https://docs.aws.amazon.com/cli/latest/reference/ec2/describe-ipam-pools.html).The --region must be the IPAM home Region.
To delete the pool, use the following command.

```
aws ec2 delete-ipam-pool \
    --ipam-pool-id {{ipam-pool-050c886a3ca41cd5b}} \
    --cascade \
    --region {{us-west-2}}
```
Output:

```
{
    "IpamPool": {
        "OwnerId": "123456789012",
        "IpamPoolId": "ipam-pool-050c886a3ca41cd5b",
        "IpamPoolArn": "arn:aws:ec2::123456789012:ipam-pool/ipam-pool-050c886a3ca41cd5b",
        "IpamScopeArn": "arn:aws:ec2::123456789012:ipam-scope/ipam-scope-0a158dde35c51107b",
        "IpamScopeType": "private",
        "IpamArn": "arn:aws:ec2::123456789012:ipam/ipam-005f921c17ebd5107",
        "IpamRegion": "us-west-2",
        "Locale": "None",
        "PoolDepth": 1,
        "State": "delete-in-progress",
        "Description": "example",
        "AutoImport": false,
        "AddressFamily": "ipv4",
        "AllocationMinNetmaskLength": 0,
        "AllocationMaxNetmaskLength": 32
    }
}
```
For more information, see [Delete a pool](https://docs.aws.amazon.com/vpc/latest/ipam/delete-pool-ipam.html) in the *Amazon VPC IPAM User Guide*.
+  For API details, see [DeleteIpamPool](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-ipam-pool.html) in *AWS CLI Command Reference*.

## delete-ipam-resource-discovery

<a name="ec2_DeleteIpamResourceDiscovery_cli_topic"></a>

The following code example shows how to use delete-ipam-resource-discovery.

AWS CLI
To delete a resource discovery
The following delete-ipam-resource-discovery example deletes a resource discovery. In this example, you're an IPAM delegated admin who wants to delete a non-default resource discovery that you created to share with another IPAM admin during the process of integrating IPAM with accounts outside of your organization.
To complete this request:
The --region must be the Region where you created the resource discovery.You cannot delete a default resource discovery if "IsDefault": true. A default resource discovery is one that is created automatically in the account that creates an IPAM. To delete a default resource discovery, you have to delete the IPAM.
To delete the resource discovery, use the following command.

```
aws ec2 delete-ipam-resource-discovery \
    --ipam-resource-discovery-id {{ipam-res-disco-0e39761475298ee0f}} \
    --region {{us-west-2}}
```
Output:

```
{
    "IpamResourceDiscovery": {
        "OwnerId": "123456789012",
        "IpamResourceDiscoveryId": "ipam-res-disco-0e39761475298ee0f",
        "IpamResourceDiscoveryArn": "arn:aws:ec2::123456789012:ipam-resource-discovery/ipam-res-disco-0e39761475298ee0f",
        "IpamResourceDiscoveryRegion": "us-west-2",
        "OperatingRegions": [
            {
                "RegionName": "us-west-2"
            }
        ],
        "IsDefault": false,
        "State": "delete-in-progress"
    }
}
```
For more information about resource discoveries, see [Work with resource discoveries](https://docs.aws.amazon.com/vpc/latest/ipam/res-disc-work-with.html) in the *Amazon VPC IPAM User Guide*.
+  For API details, see [DeleteIpamResourceDiscovery](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-ipam-resource-discovery.html) in *AWS CLI Command Reference*.
