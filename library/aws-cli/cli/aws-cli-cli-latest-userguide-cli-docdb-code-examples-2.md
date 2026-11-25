---
title: "Amazon DocumentDB examples using AWS CLI: apply-pending-maintenance-action"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_docdb_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon DocumentDB examples using AWS CLI: apply-pending-maintenance-action."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples-3.md
---

# Amazon DocumentDB examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_docdb_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon DocumentDB examples using AWS CLI: apply-pending-maintenance-action.

## apply-pending-maintenance-action

<a name="docdb_ApplyPendingMaintenanceAction_cli_topic"></a>

The following code example shows how to use apply-pending-maintenance-action.

AWS CLI
To have pending maintenance actions take place during the next maintenance window
The following apply-pending-maintenance-action example causes all system-update actions to be performed during the next scheduled maintenance window.

```
aws docdb apply-pending-maintenance-action \
    --resource-identifier {{arn:aws:rds:us-west-2:123456789012:cluster:sample-cluster}} \
    --apply-action {{system-update}} \
    --opt-in-type {{next-maintenance}}
```
This command produces no output.
For more information, see [Applying Amazon DocumentDB Updates](https://docs.aws.amazon.com/documentdb/latest/developerguide/db-instance-maintain.html#db-instance-updates-apply) in the *Amazon DocumentDB Developer Guide*.
+  For API details, see [ApplyPendingMaintenanceAction](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/docdb/apply-pending-maintenance-action.html) in *AWS CLI Command Reference*.

## copy-db-cluster-parameter-group

<a name="docdb_CopyDbClusterParameterGroup_cli_topic"></a>

The following code example shows how to use copy-db-cluster-parameter-group.

AWS CLI
To duplicate an existing DB cluster parameter group
The following copy-db-cluster-parameter-group example makes a copy of the parameter group custom-docdb3-6 named custom-docdb3-6-copy. When making the copy it adds tags to the new parameter group.

```
aws docdb copy-db-cluster-parameter-group \
    --source-db-cluster-parameter-group-identifier {{custom-docdb3-6}} \
    --target-db-cluster-parameter-group-identifier {{custom-docdb3-6-copy}} \
    --target-db-cluster-parameter-group-description {{"Copy of custom-docdb3-6"}} \
    --tags Key="CopyNumber",Value="1" Key="Modifiable",Value="Yes"
```
Output:

```
{
    "DBClusterParameterGroup": {
        "DBParameterGroupFamily": "docdb3.6",
        "DBClusterParameterGroupArn": "arn:aws:rds:us-west-2:12345678901:cluster-pg:custom-docdb3-6-copy",
        "DBClusterParameterGroupName": "custom-docdb3-6-copy",
        "Description": "Copy of custom-docdb3-6"
    }
}
```
For more information, see [Copying an Amazon DocumentDB Cluster Parameter Group](https://docs.aws.amazon.com/documentdb/latest/developerguide/db-cluster-parameter-group-copy.html) in the *Amazon DocumentDB Developer Guide*.
+  For API details, see [CopyDbClusterParameterGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/docdb/copy-db-cluster-parameter-group.html) in *AWS CLI Command Reference*.

## copy-db-cluster-snapshot

<a name="docdb_CopyDbClusterSnapshot_cli_topic"></a>

The following code example shows how to use copy-db-cluster-snapshot.

AWS CLI
To create a copy of a snapshot
The following copy-db-cluster-snapshot example makes a copy of sample-cluster-snapshot named sample-cluster-snapshot-copy. The copy has all the tags of the original plus a new tag with the key name CopyNumber.

```
aws docdb copy-db-cluster-snapshot \
    --source-db-cluster-snapshot-identifier {{sample-cluster-snapshot}} \
    --target-db-cluster-snapshot-identifier {{sample-cluster-snapshot-copy}} \
    --copy-tags \
    --tags Key="CopyNumber",Value="1"
```
This command produces no output.
For more information, see [Copying a Cluster Snapshot](https://docs.aws.amazon.com/documentdb/latest/developerguide/backup-restore.db-cluster-snapshot-copy.html) in the *Amazon DocumentDB Developer Guide*.
+  For API details, see [CopyDbClusterSnapshot](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/docdb/copy-db-cluster-snapshot.html) in *AWS CLI Command Reference*.
