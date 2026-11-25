---
title: "Amazon EC2 examples using AWS CLI: describe-instances (cont. 16)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: describe-instances (cont. 16)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-147.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-149.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: describe-instances (cont. 16).

## describe-instances (cont. 16)

```
[
    [
        {
            "AvailabilityZone": "us-west-2c",
            "GroupName": "HDFS-Group-A",
            "PartitionNumber": 3,
            "Tenancy": "default"
        }

    ]
]
```
For more information, see [Describing instances in a placement group](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/placement-groups.html) in the *Amazon EC2 User Guide*.
Example 12: To filter to instances with the specified placement group and partition number
The following describe-instances example filters the results to only those instances with the specified placement group and partition number.

```
aws ec2 describe-instances \
    --filters {{"Name=placement-group-name,Values=HDFS-Group-A"}} {{"Name=placement-partition-number,Values=7"}}
```
The following example output shows only the relevant information.
Output:

## describe-instances (cont. 17)

```
{
    "Reservations": [
        {
            "Instances": [
                {
                    "InstanceId": "i-0123a4567abcd1234",
                    "InstanceType": "r4.large",
                    "Placement": {
                        "AvailabilityZone": "us-west-2c",
                        "GroupName": "HDFS-Group-A",
                        "PartitionNumber": 7,
                        "Tenancy": "default"
                    }
                },
                {
                    "InstanceId": "i-9876a5432abcd9876",
                    "InstanceType": "r4.large",
                    "Placement": {
                        "AvailabilityZone": "us-west-2c",
                        "GroupName": "HDFS-Group-A",
                        "PartitionNumber": 7,
                        "Tenancy": "default"
                    }
                }
            ]
        }
    ]
}
```
For more information, see [Describing instances in a placement group](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/placement-groups.html) in the *Amazon EC2 User Guide*.
Example 13: To filter to instances that are configured to allow access to tags from instance metadata
The following describe-instances example filters the results to only those instances that are configured to allow access to instance tags from instance metadata.

```
aws ec2 describe-instances \
    --filters {{"Name=metadata-options.instance-metadata-tags,Values=enabled"}} \
    --query {{"Reservations[*].Instances[*].InstanceId"}} \
    --output {{text}}
```
Output:

```
i-1234567890abcdefg
i-abcdefg1234567890
i-11111111aaaaaaaaa
i-aaaaaaaa111111111
```
For more information, see [Work with instance tags in instance metadata](https://docs.aws.amazon.com/en_us/AWSEC2/latest/UserGuide/Using_Tags.html) in the *Amazon EC2 User Guide*.
+  For API details, see [DescribeInstances](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-instances.html) in *AWS CLI Command Reference*.

## describe-internet-gateways

<a name="ec2_DescribeInternetGateways_cli_topic"></a>

The following code example shows how to use describe-internet-gateways.

AWS CLI
To describe an internet gateway
The following describe-internet-gateways example describes the specified internet gateway.

```
aws ec2 describe-internet-gateways \
    --internet-gateway-ids {{igw-0d0fb496b3EXAMPLE}}
```
Output:

```
{
    "InternetGateways": [
        {
            "Attachments": [
                {
                    "State": "available",
                    "VpcId": "vpc-0a60eb65b4EXAMPLE"
                }
            ],
            "InternetGatewayId": "igw-0d0fb496b3EXAMPLE",
            "OwnerId": "123456789012",
            "Tags": [
                {
                    "Key": "Name",
                    "Value": "my-igw"
                }
            ]
        }
    ]
}
```
For more information, see [Internet gateways](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Internet_Gateway.html) in the *Amazon VPC User Guide*.
+  For API details, see [DescribeInternetGateways](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-internet-gateways.html) in *AWS CLI Command Reference*.
