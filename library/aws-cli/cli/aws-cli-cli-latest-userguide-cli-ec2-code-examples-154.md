---
title: "Amazon EC2 examples using AWS CLI: describe-ipv6-pools"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: describe-ipv6-pools."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-153.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-155.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: describe-ipv6-pools.

## describe-ipv6-pools

<a name="ec2_DescribeIpv6Pools_cli_topic"></a>

The following code example shows how to use describe-ipv6-pools.

AWS CLI
To describe your IPv6 address pools
The following describe-ipv6-pools example displays details for all of your IPv6 address pools.

```
aws ec2 describe-ipv6-pools
```
Output:

```
{
    "Ipv6Pools": [
        {
            "PoolId": "ipv6pool-ec2-012345abc12345abc",
            "PoolCidrBlocks": [
                {
                    "Cidr": "2001:db8:123::/48"
                }
            ],
            "Tags": [
                {
                    "Key": "pool-1",
                    "Value": "public"
                }
            ]
        }
    ]
}
```
For more information, see [Bring your own IP addresses (BYOIP) to Amazon EC2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-byoip.html) in the *Amazon EC2 User Guide*.
+  For API details, see [DescribeIpv6Pools](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-ipv6-pools.html) in *AWS CLI Command Reference*.

## describe-key-pairs

<a name="ec2_DescribeKeyPairs_cli_topic"></a>

The following code example shows how to use describe-key-pairs.

AWS CLI
To display a key pair
The following describe-key-pairs example displays information about the specified key pair.

```
aws ec2 describe-key-pairs \
    --key-names {{my-key-pair}}
```
Output:

```
{
    "KeyPairs": [
        {
            "KeyPairId": "key-0b94643da6EXAMPLE",
            "KeyFingerprint": "1f:51:ae:28:bf:89:e9:d8:1f:25:5d:37:2d:7d:b8:ca:9f:f5:f1:6f",
            "KeyName": "my-key-pair",
            "KeyType": "rsa",
            "Tags": [],
            "CreateTime": "2022-05-27T21:51:16.000Z"
        }
    ]
}
```
For more information, see [Describe public keys](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/describe-keys.html) in the *Amazon EC2 User Guide*.
+  For API details, see [DescribeKeyPairs](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-key-pairs.html) in *AWS CLI Command Reference*.

## describe-launch-template-versions

<a name="ec2_DescribeLaunchTemplateVersions_cli_topic"></a>

The following code example shows how to use describe-launch-template-versions.

AWS CLI
To describe launch template versions
The following describe-launch-template-versions example describes the versions of the specified launch template.

```
aws ec2 describe-launch-template-versions \
    --launch-template-id {{lt-068f72b72934aff71}}
```
Output:
