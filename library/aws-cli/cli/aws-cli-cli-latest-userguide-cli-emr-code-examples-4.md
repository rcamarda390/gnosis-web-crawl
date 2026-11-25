---
title: "Amazon EMR examples using AWS CLI: create-cluster (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_emr_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EMR examples using AWS CLI: create-cluster (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-emr-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-emr-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-emr-code-examples-5.md
---

# Amazon EMR examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_emr_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EMR examples using AWS CLI: create-cluster (cont. 1).

## create-cluster (cont. 1)

```
aws emr create-cluster \
    --release-label {{emr-5.14.0}} \
    --service-role {{EMR_DefaultRole}} \
    --ec2-attributes InstanceProfile=EMR_EC2_DefaultRole,SubnetIds=['subnet-ab12345c','subnet-de67890f'] \
    --instance-fleets InstanceFleetType=MASTER,TargetOnDemandCapacity=1,InstanceTypeConfigs=['{InstanceType=m4.large}'] InstanceFleetType=CORE,TargetSpotCapacity=11,InstanceTypeConfigs=['{InstanceType=m4.large,BidPrice=0.5,WeightedCapacity=3}','{InstanceType=m4.2xlarge,BidPrice=0.9,WeightedCapacity=5}'],LaunchSpecifications={SpotSpecification='{TimeoutDurationMinutes=120,TimeoutAction=SWITCH_TO_ON_DEMAND}'}
```
Output:

```
{
    "ClusterId": "j-1K48XXXXXXHCB",
    "ClusterArn": "arn:aws:elasticmapreduce:us-west-2:123456789012:cluster/j-1K48XXXXXXHCB"
}
```
Example 4: To create a cluster with default roles
The following create-cluster example uses the --use-default-roles parameter to specify the default service role and instance profile.

```
aws emr create-cluster \
    --release-label {{emr-5.9.0}} \
    --use-default-roles \
    --instance-groups {{InstanceGroupType=MASTER,InstanceCount=1,InstanceType=m4.large}} {{InstanceGroupType=CORE,InstanceCount=2,InstanceType=m4.large}} \
    --auto-terminate
```
Output:

```
{
    "ClusterId": "j-1K48XXXXXXHCB",
    "ClusterArn": "arn:aws:elasticmapreduce:us-west-2:123456789012:cluster/j-1K48XXXXXXHCB"
}
```
Example 5: To create a cluster and specify the applications to install
The following create-cluster example uses the --applications parameter to specify the applications that Amazon EMR installs. This example installs Hadoop, Hive and Pig.

```
aws emr create-cluster \
    --applications {{Name=Hadoop}} {{Name=Hive}} {{Name=Pig}} \
    --release-label {{emr-5.9.0}} \
    --instance-groups {{InstanceGroupType=MASTER,InstanceCount=1,InstanceType=m4.large}} {{InstanceGroupType=CORE,InstanceCount=2,InstanceType=m4.large}} \
    --auto-terminate
```
Output:

## create-cluster (cont. 2)

```
{
    "ClusterId": "j-1K48XXXXXXHCB",
    "ClusterArn": "arn:aws:elasticmapreduce:us-west-2:123456789012:cluster/j-1K48XXXXXXHCB"
}
```
Example 6: To create a cluster that includes Spark
The following create-cluster example installs Spark.

```
aws emr create-cluster \
    --release-label {{emr-5.9.0}} \
    --applications {{Name=Spark}} \
    --ec2-attributes {{KeyName=myKey}} \
    --instance-groups {{InstanceGroupType=MASTER,InstanceCount=1,InstanceType=m4.large}} {{InstanceGroupType=CORE,InstanceCount=2,InstanceType=m4.large}} \
    --auto-terminate
```
Output:

```
{
    "ClusterId": "j-1K48XXXXXXHCB",
    "ClusterArn": "arn:aws:elasticmapreduce:us-west-2:123456789012:cluster/j-1K48XXXXXXHCB"
}
```
Example 7: To specify a custom AMI to use for cluster instances
The following create-cluster example creates a cluster instance based on the Amazon Linux AMI with ID ami-a518e6df.

```
aws emr create-cluster \
    --name {{"Cluster with My Custom AMI"}} \
    --custom-ami-id {{ami-a518e6df}} \
    --ebs-root-volume-size {{20}} \
    --release-label {{emr-5.9.0}} \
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
Example 8: To customize application configurations
The following create-cluster examples use the --configurations parameter to specify a JSON configuration file that contains application customizations for Hadoop. For more information, see [Configuring Applications](https://docs.aws.amazon.com/emr/latest/ReleaseGuide/emr-configure-apps.html) in the *Amazon EMR Release Guide*.
Contents of configurations.json:
