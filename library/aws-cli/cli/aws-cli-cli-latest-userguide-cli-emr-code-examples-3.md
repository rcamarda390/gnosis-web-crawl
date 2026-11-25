---
title: "Amazon EMR examples using AWS CLI: add-steps (cont. 3)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_emr_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EMR examples using AWS CLI: add-steps (cont. 3)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-emr-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-emr-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-emr-code-examples-4.md
---

# Amazon EMR examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_emr_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EMR examples using AWS CLI: add-steps (cont. 3).

## add-steps (cont. 3)

```
Name, ActionOnFailure
```
Output:

```
{
    "StepIds":[
        "s-XXXXXXXX",
        "s-YYYYYYYY"
    ]
}
```
For more information, see [Submit work to an Amazon EMR cluster](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-work-with-steps.html) in the *Amazon EMR Management Guide*.
+  For API details, see [AddSteps](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/emr/add-steps.html) in *AWS CLI Command Reference*.

## add-tags

<a name="emr_AddTags_cli_topic"></a>

The following code example shows how to use add-tags.

AWS CLI
To add tags to a cluster
The following add-tags example adds tags to the specified cluster.

```
aws emr add-tags \
    --resource-id {{j-xxxxxxx}} \
    --tags name="John Doe" {{age=29}} {{sex=male}} address="123 East NW Seattle"
```
This command produces no output.
To list the tags of the cluster, run the following describe-cluster command.

```
aws emr describe-cluster \
    --cluster-id {{j-xxxxxxx}} \
    --query {{Cluster.Tags}}
```
Output:

```
[
    {
        "Value": "male",
        "Key": "sex"
    },
    {
        "Value": "123 East NW Seattle",
        "Key": "address"
    },
    {
        "Value": "John Doe",
        "Key": "name"
    },
    {
        "Value": "29",
        "Key": "age"
    }
]
```
For more information, see [Tag and categorize Amazon EMR cluster resources](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-plan-tags.html) in the *Amazon EMR Management Guide*.
+  For API details, see [AddTags](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/emr/add-tags.html) in *AWS CLI Command Reference*.

## create-cluster

<a name="emr_CreateCluster_cli_topic"></a>

The following code example shows how to use create-cluster.

AWS CLI
Example 1: To create a cluster
The following create-cluster example creates a simple EMR cluster.

```
aws emr create-cluster \
    --release-label {{emr-5.14.0}} \
    --instance-type {{m4.large}} \
    --instance-count {{2}}
```
Output:

```
{
    "ClusterId": "j-1K48XXXXXXHCB",
    "ClusterArn": "arn:aws:elasticmapreduce:us-west-2:123456789012:cluster/j-1K48XXXXXXHCB"
}
```
This example and most of the following examples assume that you specified your Amazon EMR service role and Amazon EC2 instance profile. If you have not done this, you must specify each required IAM role or use the --use-default-roles parameter when creating your cluster. For more information about specifying IAM roles, see [Configure IAM Roles for Amazon EMR Permissions to AWS Services](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-iam-roles.html) in the *Amazon EMR Management Guide*.
Example 2: To create an Amazon EMR cluster with default ServiceRole and InstanceProfile roles
The following create-cluster example creates an Amazon EMR cluster that uses the --instance-groups configuration.

```
aws emr create-cluster \
    --release-label {{emr-5.14.0}} \
    --service-role {{EMR_DefaultRole}} \
    --ec2-attributes {{InstanceProfile=EMR_EC2_DefaultRole}} \
    --instance-groups {{InstanceGroupType=MASTER,InstanceCount=1,InstanceType=m4.large}} {{InstanceGroupType=CORE,InstanceCount=2,InstanceType=m4.large}}
```
Output:

```
{
    "ClusterId": "j-1K48XXXXXXHCB",
    "ClusterArn": "arn:aws:elasticmapreduce:us-west-2:123456789012:cluster/j-1K48XXXXXXHCB"
}
```
Example 3: To create an Amazon EMR cluster that uses an instance fleet
The following create-cluster example creates an Amazon EMR cluster that uses the --instance-fleets configuration, specifying two instance types for each fleet and two EC2 Subnets.
