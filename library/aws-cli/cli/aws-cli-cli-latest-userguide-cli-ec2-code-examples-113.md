---
title: "Amazon EC2 examples using AWS CLI: describe-dhcp-options (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: describe-dhcp-options (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-112.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-114.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: describe-dhcp-options (cont. 2).

## describe-dhcp-options (cont. 2)

```
aws ec2 describe-dhcp-options \
    --filters {{Name=key,Values=domain-name-servers}} {{Name=value,Values=example.com}} \
    --query {{"DhcpOptions[*].[DhcpConfigurations,DhcpOptionsId]"}}
```
Output:

```
[
    [
        [
            {
                "Key": "domain-name",
                "Values": [
                    {
                        "Value": "example.com"
                    }
                ]
            },
            {
                "Key": "domain-name-servers",
                "Values": [
                    {
                        "Value": "172.16.16.16"
                    }
                ]
            }
        ],
        "dopt-001122334455667ab"
    ]
]
```
For more information, see [Working with DHCP Option Sets](https://docs.aws.amazon.com/vpc/latest/userguide/DHCPOptionSet.html) in the *AWS VPC User Guide*.
+  For API details, see [DescribeDhcpOptions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-dhcp-options.html) in *AWS CLI Command Reference*.

## describe-egress-only-internet-gateways

<a name="ec2_DescribeEgressOnlyInternetGateways_cli_topic"></a>

The following code example shows how to use describe-egress-only-internet-gateways.

AWS CLI
To describe your egress-only Internet gateways
The following describe-egress-only-internet-gateways example describes your egress-only Internet gateways.

```
aws ec2 describe-egress-only-internet-gateways
```
Output:

```
{
    "EgressOnlyInternetGateways": [
        {
            "EgressOnlyInternetGatewayId": "eigw-015e0e244e24dfe8a",
            "Attachments": [
                {
                    "State": "attached",
                    "VpcId": "vpc-0c62a468"
                }
            ]
        }
    ]
}
```
For more information, see [Enable outbound IPv6 traffic using an egress-only internet gateway](https://docs.aws.amazon.com/vpc/latest/userguide/egress-only-internet-gateway.html) in the *Amazon VPC User Guide*.
+  For API details, see [DescribeEgressOnlyInternetGateways](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-egress-only-internet-gateways.html) in *AWS CLI Command Reference*.

## describe-elastic-gpus

<a name="ec2_DescribeElasticGpus_cli_topic"></a>

The following code example shows how to use describe-elastic-gpus.

AWS CLI
To describe an Elastic GPU
The following describe-elastic-gpus example describes the specified Elastic GPU.

```
aws ec2 describe-elastic-gpus \
    --elastic-gpu-ids {{egpu-12345678901234567890abcdefghijkl}}
```
Output:

```
{
    "ElasticGpuSet": [
        {
            "ElasticGpuId": "egpu-12345678901234567890abcdefghijkl",
            "AvailabilityZone": "us-west-2a",
            "ElasticGpuType": "eg1.medium",
            "ElasticGpuHealth": {
                "Status": "OK"
            },
            "ElasticGpuState": "ATTACHED",
            "InstanceId": "i-1234567890abcdef0"
        }
    ]
}
```
+  For API details, see [DescribeElasticGpus](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-elastic-gpus.html) in *AWS CLI Command Reference*.
