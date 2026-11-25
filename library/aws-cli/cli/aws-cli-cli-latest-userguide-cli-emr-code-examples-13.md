---
title: "Amazon EMR examples using AWS CLI: create-cluster (cont. 19)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_emr_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EMR examples using AWS CLI: create-cluster (cont. 19)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-emr-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-emr-code-examples-12.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-emr-code-examples-14.md
---

# Amazon EMR examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_emr_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EMR examples using AWS CLI: create-cluster (cont. 19).

## create-cluster (cont. 19)

```
aws emr create-cluster \
    --release-label {{emr-5.30.0}} \
    --service-role {{EMR_DefaultRole}} \
    --ec2-attributes {{InstanceProfile=EMR_EC2_DefaultRole}} \
    --instance-groups {{InstanceGroupType=MASTER,InstanceCount=3,InstanceType=m4.large}} {{InstanceGroupType=CORE,InstanceCount=1,InstanceType=m4.large}} \
    --placement-group-configs {{InstanceRole=MASTER}}
```
Output:

```
{
    "ClusterId": "j-1K48XXXXXXHCB",
    "ClusterArn": "arn:aws:elasticmapreduce:us-west-2:123456789012:cluster/j-1K48XXXXXXHCB"
}
```
The following create-cluster example creates an Amazon EMR cluster that uses the "--auto-termination-policy" configuration to place an automatic idle termination threshold for the cluster.

```
aws emr create-cluster \
    --release-label {{emr-5.34.0}} \
    --service-role {{EMR_DefaultRole}} \
    --ec2-attributes {{InstanceProfile=EMR_EC2_DefaultRole}} \
    --instance-groups {{InstanceGroupType=MASTER,InstanceCount=1,InstanceType=m4.large}} {{InstanceGroupType=CORE,InstanceCount=1,InstanceType=m4.large}} \
    --auto-termination-policy {{IdleTimeout=100}}
```
Output:

```
{
    "ClusterId": "j-1K48XXXXXXHCB",
    "ClusterArn": "arn:aws:elasticmapreduce:us-west-2:123456789012:cluster/j-1K48XXXXXXHCB"
}
```
The following create-cluster example creates an Amazon EMR cluster that uses the "--os-release-label" to define an Amazon Linux release for cluster launch.

```
aws emr create-cluster \
    --release-label {{emr-6.6.0}} \
    --os-release-label {{2.0.20220406.1}} \
    --service-role {{EMR_DefaultRole}} \
    --ec2-attributes {{InstanceProfile=EMR_EC2_DefaultRole}} \
    --instance-groups {{InstanceGroupType=MASTER,InstanceCount=1,InstanceType=m4.large}} {{InstanceGroupType=CORE,InstanceCount=1,InstanceType=m4.large}}
```
Output:

## create-cluster (cont. 20)

```
{
    "ClusterId": "j-1K48XXXXXXHCB",
    "ClusterArn": "arn:aws:elasticmapreduce:us-west-2:123456789012:cluster/j-1K48XXXXXXHCB"
}
```
Example 24: To specify an EBS root volume attributes: size, iops and throughput for cluster instances created with EMR releases 6.15.0 and later
The following create-cluster example creates an Amazon EMR cluster that uses root volume attributes to configure root volumes specifications for the EC2 instances.

```
aws emr create-cluster \
    --name {{"Cluster with My Custom AMI"}} \
    --custom-ami-id {{ami-a518e6df}} \
    --ebs-root-volume-size {{20}} \
    --ebs-root-volume-iops {{3000}} \
    --ebs-root-volume-throughput {{125}} \
    --release-label {{emr-6.15.0}} \
    --use-default-roles \
    --instance-count {{2}} \
    --instance-type {{m4.large}}
```
Output:

```
{
    "ClusterId": "j-1K48XXXXXXHCB",
    "ClusterArn": "arn:aws:elasticmapreduce:us-west-2:123456789012:cluster/j-1K48XXXXXXHCB"
}
```
+  For API details, see [CreateCluster](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/emr/create-cluster.html) in *AWS CLI Command Reference*.

## create-default-roles

<a name="emr_CreateDefaultRoles_cli_topic"></a>

The following code example shows how to use create-default-roles.

AWS CLI
To create the default IAM role for EC2
The following create-default-roles example creates the default IAM role for EC2. If the role already exists, the command returns nothing.

```
aws emr create-default-roles
```
Output:
