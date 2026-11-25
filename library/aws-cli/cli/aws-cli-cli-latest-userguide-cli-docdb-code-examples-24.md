---
title: "Amazon DocumentDB examples using AWS CLI: modify-db-cluster-parameter-group"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_docdb_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon DocumentDB examples using AWS CLI: modify-db-cluster-parameter-group."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples-23.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples-25.md
---

# Amazon DocumentDB examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_docdb_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon DocumentDB examples using AWS CLI: modify-db-cluster-parameter-group.

## modify-db-cluster-parameter-group

<a name="docdb_ModifyDbClusterParameterGroup_cli_topic"></a>

The following code example shows how to use modify-db-cluster-parameter-group.

AWS CLI
To modify an Amazon DocumentDB DB cluster parameter group
The following modify-db-cluster-parameter-group example modifies the Amazon DocumentDB cluster parameter group custom3-6-param-grp by setting the two parameters audit_logs and ttl_monitor to enabled. The changes are applied at the next reboot.

```
aws docdb modify-db-cluster-parameter-group \
    --db-cluster-parameter-group-name {{custom3-6-param-grp}} \
    --parameters {{ParameterName=audit_logs,ParameterValue=enabled,ApplyMethod=pending-reboot}} {{ParameterName=ttl_monitor,ParameterValue=enabled,ApplyMethod=pending-reboot}}
```
Output:

```
{
    "DBClusterParameterGroupName": "custom3-6-param-grp"
}
```
For more information, see [Modifying an Amazon DocumentDB Cluster Parameter Group](https://docs.aws.amazon.com/documentdb/latest/developerguide/db-cluster-parameter-group-modify.html) in the *Amazon DocumentDB Developer Guide*.
+  For API details, see [ModifyDbClusterParameterGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/docdb/modify-db-cluster-parameter-group.html) in *AWS CLI Command Reference*.

## modify-db-cluster-snapshot-attribute

<a name="docdb_ModifyDbClusterSnapshotAttribute_cli_topic"></a>

The following code example shows how to use modify-db-cluster-snapshot-attribute.

AWS CLI
Example 1: To add an attribute to an Amazon DocumentDB snapshot
The following modify-db-cluster-snapshot-attribute example adds four attribute values to an Amazon DocumentDB cluster snapshot.

```
aws docdb modify-db-cluster-snapshot-attribute \
    --db-cluster-snapshot-identifier {{sample-cluster-snapshot}} \
    --attribute-name {{restore}} \
    --values-to-add {{123456789111}} {{123456789222}} {{123456789333}}
```
Output:

```
{
    "DBClusterSnapshotAttributesResult": {
        "DBClusterSnapshotAttributes": [
            {
                "AttributeName": "restore",
                "AttributeValues": [
                    "123456789111",
                    "123456789222",
                    "123456789333"
                ]
            }
        ],
        "DBClusterSnapshotIdentifier": "sample-cluster-snapshot"
    }
}
```
Example 2: To remove attributes from an Amazon DocumentDB snapshot
The following modify-db-cluster-snapshot-attribute example removes two attribute values from an Amazon DocumentDB cluster snapshot.

```
aws docdb modify-db-cluster-snapshot-attribute \
    --db-cluster-snapshot-identifier {{sample-cluster-snapshot}} \
    --attribute-name {{restore}} \
    --values-to-remove {{123456789222}}
```
Output:

## modify-db-cluster-snapshot-attribute (cont. 1)

```
{
    "DBClusterSnapshotAttributesResult": {
        "DBClusterSnapshotAttributes": [
            {
                "AttributeName": "restore",
                "AttributeValues": [
                    "123456789111",
                    "123456789333"
                ]
            }
        ],
        "DBClusterSnapshotIdentifier": "sample-cluster-snapshot"
    }
}
```
For more information, see [ModifyDBClusterSnapshotAttribute](https://docs.aws.amazon.com/documentdb/latest/developerguide/API_ModifyDBClusterSnapshotAttribute.html) in the *Amazon DocumentDB Developer Guide*.
+  For API details, see [ModifyDbClusterSnapshotAttribute](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/docdb/modify-db-cluster-snapshot-attribute.html) in *AWS CLI Command Reference*.
