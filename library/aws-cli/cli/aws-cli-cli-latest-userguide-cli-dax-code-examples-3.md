---
title: "DAX examples using AWS CLI: decrease-replication-factor (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_dax_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use DAX examples using AWS CLI: decrease-replication-factor (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-dax-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-dax-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-dax-code-examples-4.md
---

# DAX examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_dax_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use DAX examples using AWS CLI: decrease-replication-factor (cont. 2).

## decrease-replication-factor (cont. 2)

For more information, see [Managing DAX Clusters](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.cluster-management.html#DAX.cluster-management.custom-settings) in the *Amazon DynamoDB Developer Guide*.
+  For API details, see [DecreaseReplicationFactor](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dax/decrease-replication-factor.html) in *AWS CLI Command Reference*.

## delete-cluster

<a name="dax_DeleteCluster_cli_topic"></a>

The following code example shows how to use delete-cluster.

AWS CLI
To delete a DAX cluster
The following delete-cluster example deletes the specified DAX cluster.

```
aws dax delete-cluster \
    --cluster-name {{daxcluster}}
```
Output:

```
{
    "Cluster": {
        "ClusterName": "daxcluster",
        "ClusterArn": "arn:aws:dax:us-west-2:123456789012:cache/daxcluster",
        "TotalNodes": 3,
        "ActiveNodes": 0,
        "NodeType": "dax.r4.large",
        "Status": "deleting",
        "ClusterDiscoveryEndpoint": {
            "Address": "dd.ey3o9d.clustercfg.dax.usw2.cache.amazonaws.com",
            "Port": 8111
        },
        "PreferredMaintenanceWindow": "fri:06:00-fri:07:00",
        "SubnetGroup": "default",
        "SecurityGroups": [
            {
                "SecurityGroupIdentifier": "sg-1af6e36e",
                "Status": "active"
            }
        ],
        "IamRoleArn": "arn:aws:iam::123456789012:role/DAXServiceRoleForDynamoDBAccess",
        "ParameterGroup": {
            "ParameterGroupName": "default.dax1.0",
            "ParameterApplyStatus": "in-sync",
            "NodeIdsToReboot": []
        },
        "SSEDescription": {
            "Status": "ENABLED"
        }
    }
}
```
For more information, see [Managing DAX Clusters](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.cluster-management.html#DAX.cluster-management.deleting) in the *Amazon DynamoDB Developer Guide*.
+  For API details, see [DeleteCluster](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dax/delete-cluster.html) in *AWS CLI Command Reference*.

## delete-parameter-group

<a name="dax_DeleteParameterGroup_cli_topic"></a>

The following code example shows how to use delete-parameter-group.

AWS CLI
To delete a parameter group
The following delete-parameter-group example deletes the specified DAX parameter group.

```
aws dax  delete-parameter-group \
    --parameter-group-name {{daxparametergroup}}
```
Output:

```
{
    "DeletionMessage": "Parameter group daxparametergroup has been deleted."
}
```
For more information, see [Managing DAX Clusters](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.cluster-management.html) in the *Amazon DynamoDB Developer Guide*.
+  For API details, see [DeleteParameterGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dax/delete-parameter-group.html) in *AWS CLI Command Reference*.

## delete-subnet-group

<a name="dax_DeleteSubnetGroup_cli_topic"></a>

The following code example shows how to use delete-subnet-group.

AWS CLI
To delete a subnet group
The following delete-subnet-group example deletes the specified DAX subnet group.

```
aws dax delete-subnet-group \
    --subnet-group-name {{daxSubnetGroup}}
```
Output:

```
{
    "DeletionMessage": "Subnet group daxSubnetGroup has been deleted."
}
```
For more information, see [Managing DAX Clusters](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.cluster-management.html) in the *Amazon DynamoDB Developer Guide*.
+  For API details, see [DeleteSubnetGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dax/delete-subnet-group.html) in *AWS CLI Command Reference*.

## describe-clusters

<a name="dax_DescribeClusters_cli_topic"></a>

The following code example shows how to use describe-clusters.

AWS CLI
To return information about all provisioned DAX clusters
The following describe-clusters example displays details about all provisioned DAX clusters.

```
aws dax describe-clusters
```
Output:
