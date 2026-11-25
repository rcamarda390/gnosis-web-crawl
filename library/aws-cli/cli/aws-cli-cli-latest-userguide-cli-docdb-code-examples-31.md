---
title: "Amazon DocumentDB examples using AWS CLI: reset-db-cluster-parameter-group"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_docdb_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon DocumentDB examples using AWS CLI: reset-db-cluster-parameter-group."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples-30.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples-32.md
---

# Amazon DocumentDB examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_docdb_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon DocumentDB examples using AWS CLI: reset-db-cluster-parameter-group.

## reset-db-cluster-parameter-group

<a name="docdb_ResetDbClusterParameterGroup_cli_topic"></a>

The following code example shows how to use reset-db-cluster-parameter-group.

AWS CLI
Example 1: To reset the specified parameter value to its defaults in an Amazon DocumentDB parameter group
The following reset-db-cluster-parameter-group example resets the parameter ttl_monitor in the Amazon DocumentDB parameter group custom3-6-param-grp to its default value.

```
aws docdb reset-db-cluster-parameter-group \
    --db-cluster-parameter-group-name {{custom3-6-param-grp}} \
    --parameters {{ParameterName=ttl_monitor,ApplyMethod=immediate}}
```
Output:

```
{
    "DBClusterParameterGroupName": "custom3-6-param-grp"
}
```
For more information, see title in the *Amazon DocumentDB Developer Guide*.
Example 2: To reset specified or all parameter values to their defaults in an Amazon DocumentDB parameter group
The following reset-db-cluster-parameter-group example resets all parameters in the Amazon DocumentDB parameter group custom3-6-param-grp to their default value.

```
aws docdb reset-db-cluster-parameter-group \
    --db-cluster-parameter-group-name {{custom3-6-param-grp}} \
    --reset-all-parameters
```
Output:

```
{
    "DBClusterParameterGroupName": "custom3-6-param-grp"
}
```
For more information, see [Resetting an Amazon DocumentDB Cluster Parameter Group](https://docs.aws.amazon.com/documentdb/latest/developerguide/db-cluster-parameter-group-reset.html) in the *Amazon DocumentDB Developer Guide*.
+  For API details, see [ResetDbClusterParameterGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/docdb/reset-db-cluster-parameter-group.html) in *AWS CLI Command Reference*.

## restore-db-cluster-from-snapshot

<a name="docdb_RestoreDbClusterFromSnapshot_cli_topic"></a>

The following code example shows how to use restore-db-cluster-from-snapshot.

AWS CLI
To restore an Amazon DocumentDB cluster from an automatic or manual snapshot
The following restore-db-cluster-from-snapshot example creates a new Amazon DocumentDB cluster named sample-cluster-2019-03-16-00-01-restored from the snapshot rds:sample-cluster-2019-03-16-00-01.

```
aws docdb restore-db-cluster-from-snapshot \
    --db-cluster-identifier {{sample-cluster-2019-03-16-00-01-restored}} \
    --engine {{docdb}} \
    --snapshot-identifier {{rds:sample-cluster-2019-03-16-00-01}}
```
Output:
