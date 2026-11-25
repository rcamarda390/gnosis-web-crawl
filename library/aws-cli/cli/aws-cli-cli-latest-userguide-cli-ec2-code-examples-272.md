---
title: "Amazon EC2 examples using AWS CLI: modify-network-interface-attribute (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: modify-network-interface-attribute (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-271.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-273.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: modify-network-interface-attribute (cont. 1).

## modify-network-interface-attribute (cont. 1)

```
aws ec2 modify-network-interface-attribute \
    --network-interface-id {{eni-686ea200}} \
    --no-source-dest-check
```
This command produces no output.
For more information, see [Modify network interface attributes](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/modify-network-interface-attributes.html) in the *Amazon EC2 User Guide*.
+  For API details, see [ModifyNetworkInterfaceAttribute](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-network-interface-attribute.html) in *AWS CLI Command Reference*.

## modify-private-dns-name-options

<a name="ec2_ModifyPrivateDnsNameOptions_cli_topic"></a>

The following code example shows how to use modify-private-dns-name-options.

AWS CLI
To modify the options for instance hostnames
The following modify-private-dns-name-options example disables the option to respond to DNS queries for instance hostnames with DNS A records.

```
aws ec2 modify-private-dns-name-options \
    --instance-id {{i-1234567890abcdef0}} \
    --no-enable-resource-name-dns-a-record
```
Output:

```
{
    "Return": true
}
```
For more information, see [Amazon EC2 instance hostname types](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-naming.html) in the *Amazon EC2 User Guide*.
+  For API details, see [ModifyPrivateDnsNameOptions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-private-dns-name-options.html) in *AWS CLI Command Reference*.

## modify-reserved-instances

<a name="ec2_ModifyReservedInstances_cli_topic"></a>

The following code example shows how to use modify-reserved-instances.

AWS CLI
Example 1: To modify Reserved Instances
The following modify-reserved-instances example moves a Reserved Instance to another Availability Zone in the same region.

```
aws ec2 modify-reserved-instances \
    --reserved-instances-ids {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --target-configurations {{AvailabilityZone=us-west-2c,Platform=EC2-Classic,InstanceCount=10}}
```
Output:

```
{
    "ReservedInstancesModificationId": "rimod-d3ed4335-b1d3-4de6-ab31-0f13aaf46687"
}
```
For more information, see [Modify Reserved Instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ri-modifying.html) in the *Amazon EC2 User Guide*.
Example 2: To modify the network platform of Reserved Instances
The following modify-reserved-instances example converts EC2-Classic Reserved Instances to EC2-VPC.

```
aws ec2 modify-reserved-instances \
    --reserved-instances-ids {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}} \
    --target-configurations {{AvailabilityZone=us-west-2c,Platform=EC2-VPC,InstanceCount=5}}
```
Output:

```
{
    "ReservedInstancesModificationId": "rimod-82fa9020-668f-4fb6-945d-61537009d291"
}
```
For more information, see [Modify Reserved Instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ri-modifying.html) in the *Amazon EC2 User Guide*.
Example 3: To modify the instance size of Reserved Instances
The following modify-reserved-instances example modifies a Reserved Instance that has 10 m1.small Linux/UNIX instances in us-west-2c so that 8 m1.small instances become 2 m1.large instances, and the remaining 2 m1.small become 1 m1.medium instance in the same Availability Zone.

## modify-reserved-instances (cont. 1)

```
aws ec2 modify-reserved-instances \
    --reserved-instances-ids {{a1b2c3d4-5678-90ab-cdef-EXAMPLE33333}} \
    --target-configurations {{AvailabilityZone=us-west-2c,Platform=EC2-Classic,InstanceCount=2,InstanceType=m1.large}} {{AvailabilityZone=us-west-2c,Platform=EC2-Classic,InstanceCount=1,InstanceType=m1.medium}}
```
Output:

```
{
    "ReservedInstancesModificationId": "rimod-acc5f240-080d-4717-b3e3-1c6b11fa00b6"
}
```
For more information, see [Modify Reserved Instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ri-modifying.html#ri-modification-instancemove) in the *Amazon EC2 User Guide*.
+  For API details, see [ModifyReservedInstances](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-reserved-instances.html) in *AWS CLI Command Reference*.
