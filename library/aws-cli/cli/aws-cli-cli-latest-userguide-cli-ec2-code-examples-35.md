---
title: "Amazon EC2 examples using AWS CLI: create-ipam-pool"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: create-ipam-pool."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-34.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-36.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: create-ipam-pool.

## create-ipam-pool

<a name="ec2_CreateIpamPool_cli_topic"></a>

The following code example shows how to use create-ipam-pool.

AWS CLI
To create an IPAM pool
The following create-ipam-pool example creates an IPAM pool.
For Linux, use the following command.

```
aws ec2 create-ipam-pool \
    --ipam-scope-id {{ipam-scope-02fc38cd4c48e7d38}} \
    --address-family {{ipv4}} \
    --auto-import \
    --allocation-min-netmask-length {{16}} \
    --allocation-max-netmask-length {{26}} \
    --allocation-default-netmask-length {{24}} \
    --allocation-resource-tags {{"Key=Environment,Value=Preprod"}} \
    --tag-specifications '{{ResourceType=ipam-pool,Tags=[{Key=Name,Value="Preprod pool"}]}}'
```
For Windows, use the following command.

```
aws ec2 create-ipam-pool {{^}}
    --ipam-scope-id {{ipam-scope-02fc38cd4c48e7d38}} {{^}}
    --address-family {{ipv4}} {{^}}
    --auto-import {{^}}
    --allocation-min-netmask-length {{16}} {{^}}
    --allocation-max-netmask-length {{26}} {{^}}
    --allocation-default-netmask-length {{24}} {{^}}
    --allocation-resource-tags {{"Key=Environment,Value=Preprod"}} {{^}}
    --tag-specifications ResourceType=ipam-pool,Tags=[{Key=Name,Value="Preprod pool"}]
```
Output:

## create-ipam-pool (cont. 1)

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
        "State": "create-in-progress",
        "AutoImport": true,
        "AddressFamily": "ipv4",
        "AllocationMinNetmaskLength": 16,
        "AllocationMaxNetmaskLength": 26,
        "AllocationDefaultNetmaskLength": 24,
        "AllocationResourceTags": [
            {
                "Key": "Environment",
                "Value": "Preprod"
            }
        ],
        "Tags": [
            {
                "Key": "Name",
                "Value": "Preprod pool"
            }
        ]
    }
}
```
For more information, see [Plan for IP address provisioning](https://docs.aws.amazon.com/vpc/latest/ipam/planning-ipam.html) in the *Amazon VPC IPAM User Guide*.
+  For API details, see [CreateIpamPool](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-ipam-pool.html) in *AWS CLI Command Reference*.
