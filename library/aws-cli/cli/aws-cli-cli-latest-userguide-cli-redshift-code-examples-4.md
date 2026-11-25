---
title: "Amazon Redshift examples using AWS CLI: create-cluster-parameter-group"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Redshift examples using AWS CLI: create-cluster-parameter-group."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples-5.md
---

# Amazon Redshift examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Redshift examples using AWS CLI: create-cluster-parameter-group.

## create-cluster-parameter-group

<a name="redshift_CreateClusterParameterGroup_cli_topic"></a>

The following code example shows how to use create-cluster-parameter-group.

AWS CLI
To create a cluster parameter group
The following create-cluster-parameter-group example creates a new cluster parameter group.

```
aws redshift create-cluster-parameter-group \
    --parameter-group-name {{myclusterparametergroup}} \
    --parameter-group-family {{redshift-1.0}} \
    --description {{"My first cluster parameter group"}}
```
Output:

```
{
    "ClusterParameterGroup": {
        "ParameterGroupFamily": "redshift-1.0",
        "Description": "My first cluster parameter group",
        "ParameterGroupName": "myclusterparametergroup"
    }
}
```
For more information, see [Amazon Redshift parameter groups](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-parameter-groups.html) in the *Amazon Redshift Management Guide*.
+  For API details, see [CreateClusterParameterGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/create-cluster-parameter-group.html) in *AWS CLI Command Reference*.

## create-cluster-security-group

<a name="redshift_CreateClusterSecurityGroup_cli_topic"></a>

The following code example shows how to use create-cluster-security-group.

AWS CLI
To create a cluster security group
The following create-cluster-security-group example creates a new cluster security group. By default, the output is in JSON format.

```
aws redshift create-cluster-security-group \
    --cluster-security-group-name {{mysecuritygroup}} \
    --description {{"This is my cluster security group"}}
```
Output:

```
{
    "ClusterSecurityGroup": {
        "ClusterSecurityGroupName": "mysecuritygroup",
        "Description": "This is my cluster security group",
        "EC2SecurityGroups": [],
        "IPRanges": [],
        "Tags": []
    }
}
```
You can also obtain the same information in text format using the --output text option.

```
aws redshift create-cluster-security-group \
    --cluster-security-group-name {{mysecuritygroup}} \
    --description {{"This is my cluster security group"}} \
    --output {{text}}
```
Output:

```
This is my cluster security group   123456789012    mysecuritygroup
```
For more information, see [Infrastructure security in Amazon Redshift](https://docs.aws.amazon.com/redshift/latest/mgmt/security-network-isolation.html) in the *Amazon Redshift Management Guide*.
+  For API details, see [CreateClusterSecurityGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/create-cluster-security-group.html) in *AWS CLI Command Reference*.

## create-cluster-snapshot

<a name="redshift_CreateClusterSnapshot_cli_topic"></a>

The following code example shows how to use create-cluster-snapshot.

AWS CLI
To create a cluster snapshot
The following create-cluster-snapshot example creates a new cluster snapshot. By default, the output is in JSON format.

```
aws redshift create-cluster-snapshot \
    --cluster-identifier {{mycluster}} \
    --snapshot-identifier {{my-snapshot-id}}
```
Output:

```
{
    "Snapshot": {
        "Status": "creating",
        "SnapshotCreateTime": "2013-01-22T22:20:33.548Z",
        "AvailabilityZone": "us-west-2a",
        "ClusterVersion": "1.0",
        "MasterUsername": "adminuser",
        "DBName": "dev",
        "ClusterCreateTime": "2013-01-22T21:59:29.559Z",
        "SnapshotType": "manual",
        "NodeType": "dw.hs1.xlarge",
        "ClusterIdentifier": "mycluster",
        "Port": 5439,
        "NumberOfNodes": 2,
        "SnapshotIdentifier": "my-snapshot-id"
    }
}
```
For more information, see [Creating a manual snapshot](https://docs.aws.amazon.com/redshift/latest/mgmt/snapshot-create.html) in the *Amazon Redshift Management Guide*.
+  For API details, see [CreateClusterSnapshot](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/create-cluster-snapshot.html) in *AWS CLI Command Reference*.
