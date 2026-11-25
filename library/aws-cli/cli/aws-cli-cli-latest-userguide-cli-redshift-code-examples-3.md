---
title: "Amazon Redshift examples using AWS CLI: batch-modify-cluster-snapshots"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Redshift examples using AWS CLI: batch-modify-cluster-snapshots."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples-4.md
---

# Amazon Redshift examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Redshift examples using AWS CLI: batch-modify-cluster-snapshots.

## batch-modify-cluster-snapshots

<a name="redshift_BatchModifyClusterSnapshots_cli_topic"></a>

The following code example shows how to use batch-modify-cluster-snapshots.

AWS CLI
To modify a set of cluster snapshots
The following batch-modify-cluster-snapshots example modifies the settings for a set of cluster snapshots.

```
aws redshift batch-modify-cluster-snapshots \
    --snapshot-identifier-list {{mycluster-2019-11-06-16-31}} {{mycluster-2019-11-06-16-32}} \
    --manual-snapshot-retention-period {{30}}
```
Output:

```
{
    "Resources": [
        "mycluster-2019-11-06-16-31",
        "mycluster-2019-11-06-16-32"
    ],
    "Errors": []
}
```
For more information, see [Amazon Redshift Snapshots](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-snapshots.html) in the *Amazon Redshift Cluster Management Guide*.
+  For API details, see [BatchModifyClusterSnapshots](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/batch-modify-cluster-snapshots.html) in *AWS CLI Command Reference*.

## cancel-resize

<a name="redshift_CancelResize_cli_topic"></a>

The following code example shows how to use cancel-resize.

AWS CLI
To cancel resize of a cluster
The following cancel-resize example cancels a classic resize operation for a cluster.

```
aws redshift cancel-resize \
    --cluster-identifier {{mycluster}}
```
Output:

```
{
    "TargetNodeType": "dc2.large",
    "TargetNumberOfNodes": 2,
    "TargetClusterType": "multi-node",
    "Status": "CANCELLING",
    "ResizeType": "ClassicResize",
    "TargetEncryptionType": "NONE"
}
```
For more information, see [Resizing a cluster](https://docs.aws.amazon.com/redshift/latest/mgmt/resizing-cluster.html) in the *Amazon Redshift Cluster Management Guide*.
+  For API details, see [CancelResize](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/cancel-resize.html) in *AWS CLI Command Reference*.

## copy-cluster-snapshot

<a name="redshift_CopyClusterSnapshot_cli_topic"></a>

The following code example shows how to use copy-cluster-snapshot.

AWS CLI
To copy a cluster snapshot
The following copy-cluster-snapshot example creates a copy of the automated snapshot cm:examplecluster-2013-01-22-19-27-58 named my-saved-snapshot-copy. By default, the output is in JSON format.

```
aws redshift copy-cluster-snapshot \
    --source-snapshot-identifier {{cm:examplecluster-2013-01-22-19-27-58}} \
    --target-snapshot-identifier {{my-saved-snapshot-copy}}
```
Output:

```
{
    "Snapshot": {
        "Status": "available",
        "SnapshotCreateTime": "2013-01-22T19:27:58.931Z",
        "AvailabilityZone": "us-west-2c",
        "ClusterVersion": "1.0",
        "MasterUsername": "adminuser",
        "DBName": "dev",
        "ClusterCreateTime": "2013-01-22T19:23:59.368Z",
        "SnapshotType": "manual",
        "NodeType": "dw.hs1.xlarge",
        "ClusterIdentifier": "examplecluster",
        "Port": 5439,
        "NumberOfNodes": 2,
        "SnapshotIdentifier": "my-saved-snapshot-copy"
    }
}
```
For more information, see [Copying an automated snapshot](https://docs.aws.amazon.com/redshift/latest/mgmt/snapshot-copy.html) in the *Amazon Redshift Management Guide*.
+  For API details, see [CopyClusterSnapshot](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/copy-cluster-snapshot.html) in *AWS CLI Command Reference*.
