---
title: "Amazon Redshift examples using AWS CLI: create-cluster-subnet-group"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Redshift examples using AWS CLI: create-cluster-subnet-group."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples-6.md
---

# Amazon Redshift examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Redshift examples using AWS CLI: create-cluster-subnet-group.

## create-cluster-subnet-group

<a name="redshift_CreateClusterSubnetGroup_cli_topic"></a>

The following code example shows how to use create-cluster-subnet-group.

AWS CLI
To create a cluster subnet group
The following create-cluster-subnet-group example creates a new cluster subnet group.

```
aws redshift create-cluster-subnet-group \
    --cluster-subnet-group-name {{mysubnetgroup}} \
    --description {{"My subnet group"}} \
    --subnet-ids {{subnet-763fdd1c}}
```
Output:

```
{
    "ClusterSubnetGroup": {
        "Subnets": [
            {
                "SubnetStatus": "Active",
                "SubnetIdentifier": "subnet-763fdd1c",
                "SubnetAvailabilityZone": {
                    "Name": "us-west-2a"
                }
            } ],
        "VpcId": "vpc-7e3fdd14",
        "SubnetGroupStatus": "Complete",
        "Description": "My subnet group",
        "ClusterSubnetGroupName": "mysubnetgroup"
    }
}
```
For more information, see [Subnets for Redshift resources](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-cluster-subnet-groups.html) in the *Amazon Redshift Management Guide*.
+  For API details, see [CreateClusterSubnetGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/create-cluster-subnet-group.html) in *AWS CLI Command Reference*.

## create-cluster

<a name="redshift_CreateCluster_cli_topic"></a>

The following code example shows how to use create-cluster.

AWS CLI
To create a cluster with minimal parameters
The following create-cluster example creates a cluster with the minimal set of parameters. By default, the output is in JSON format.

```
aws redshift create-cluster \
    --node-type {{dw.hs1.xlarge}} \
    --number-of-nodes {{2}} \
    --master-username {{adminuser}} \
    --master-user-password {{TopSecret1}} \
    --cluster-identifier {{mycluster}}
```
Output:

```
{
    "Cluster": {
        "NodeType": "dw.hs1.xlarge",
        "ClusterVersion": "1.0",
        "PubliclyAccessible": true,
        "MasterUsername": "adminuser",
        "ClusterParameterGroups": [
            {
                "ParameterApplyStatus": "in-sync",
                "ParameterGroupName": "default.redshift-1.0"
        } ],
        "ClusterSecurityGroups": [
            {
                "Status": "active",
                "ClusterSecurityGroupName": "default"
        } ],
        "AllowVersionUpgrade": true,
        "VpcSecurityGroups": [],
        "PreferredMaintenanceWindow": "sat:03:30-sat:04:00",
        "AutomatedSnapshotRetentionPeriod": 1,
        "ClusterStatus": "creating",
        "ClusterIdentifier": "mycluster",
        "DBName": "dev",
        "NumberOfNodes": 2,
        "PendingModifiedValues": {
            "MasterUserPassword": "****"
        }
    }
}
```
For more information, see [Creating a cluster](https://docs.aws.amazon.com/redshift/latest/mgmt/create-cluster.html) in the *Amazon Redshift Management Guide*.
+  For API details, see [CreateCluster](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/create-cluster.html) in *AWS CLI Command Reference*.
