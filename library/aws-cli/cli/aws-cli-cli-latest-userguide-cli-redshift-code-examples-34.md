---
title: "Amazon Redshift examples using AWS CLI: reboot-cluster"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Redshift examples using AWS CLI: reboot-cluster."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples-33.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples-35.md
---

# Amazon Redshift examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Redshift examples using AWS CLI: reboot-cluster.

## reboot-cluster

<a name="redshift_RebootCluster_cli_topic"></a>

The following code example shows how to use reboot-cluster.

AWS CLI
To reboot a cluster
The following reboot-cluster example reboots a cluster. By default, the output is in JSON format.

```
aws redshift reboot-cluster \
    --cluster-identifier {{mycluster}}
```
Output:

```
{
    "Cluster": {
        "NodeType": "dw.hs1.xlarge",
        "Endpoint": {
            "Port": 5439,
            "Address": "mycluster.coqoarplqhsn.us-west-2.redshift.amazonaws.com"
        },
        "ClusterVersion": "1.0",
        "PubliclyAccessible": true,
        "MasterUsername": "adminuser",
        "ClusterParameterGroups": [
            {
                "ParameterApplyStatus": "in-sync",
                "ParameterGroupName": "default.redshift-1.0"
            }
        ],
        "ClusterSecurityGroups": [
            {
                "Status": "active",
                "ClusterSecurityGroupName": "default"
            }
        ],
        "AllowVersionUpgrade": true,
        "VpcSecurityGroups": [],
        "AvailabilityZone": "us-west-2a",
        "ClusterCreateTime": "2013-01-22T21:59:29.559Z",
        "PreferredMaintenanceWindow": "sun:23:15-mon:03:15",
        "AutomatedSnapshotRetentionPeriod": 1,
        "ClusterStatus": "rebooting",
        "ClusterIdentifier": "mycluster",
        "DBName": "dev",
        "NumberOfNodes": 2,
        "PendingModifiedValues": {}
    }
}
```
For more information, see [Rebooting a cluster](https://docs.aws.amazon.com/redshift/latest/mgmt/reboot-cluster.html) in the *Amazon Redshift Management Guide*.
+  For API details, see [RebootCluster](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/reboot-cluster.html) in *AWS CLI Command Reference*.

## reset-cluster-parameter-group

<a name="redshift_ResetClusterParameterGroup_cli_topic"></a>

The following code example shows how to use reset-cluster-parameter-group.

AWS CLI
To reset parameters in a parameter group
The following reset-cluster-parameter-group example resets all of the parameters in a parameter group.

```
aws redshift reset-cluster-parameter-group \
    --parameter-group-name {{myclusterparametergroup}} \
    --reset-all-parameters
```
Output:

```
{
    "ParameterGroupName": "myclusterparametergroup",
    "ParameterGroupStatus": "Your parameter group has been updated but changes won't get applied until you reboot the associated Clusters."
}
```
For more information, see [Amazon Redshift parameter groups](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-parameter-groups.html) in the *Amazon Redshift Management Guide*.
+  For API details, see [ResetClusterParameterGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/reset-cluster-parameter-group.html) in *AWS CLI Command Reference*.

## resize-cluster

<a name="redshift_ResizeCluster_cli_topic"></a>

The following code example shows how to use resize-cluster.

AWS CLI
To resize cluster
The following resize-cluster example resizes the specified cluster.

```
aws redshift resize-cluster \
    --cluster-identifier {{mycluster}} \
    --cluster-type {{multi-node}} \
    --node-type {{dc2.large}} \
    --number-of-nodes {{6}} \
    --classic
```
Output:
