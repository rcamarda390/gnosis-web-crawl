---
title: "Amazon RDS examples using AWS CLI: modify-db-shard-group"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon RDS examples using AWS CLI: modify-db-shard-group."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-78.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-80.md
---

# Amazon RDS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon RDS examples using AWS CLI: modify-db-shard-group.

## modify-db-shard-group

<a name="rds_ModifyDbShardGroup_cli_topic"></a>

The following code example shows how to use modify-db-shard-group.

AWS CLI
To modify a DB shard group
The following modify-db-shard-group example changes the maximum capacity of a DB shard group to 1000 Aurora capacity units (ACUs). To see the new maximum capacity after the change is applied, use the describe-db-shard-groups command.

```
aws rds modify-db-shard-group \
    --db-shard-group-identifier {{my-db-shard-group}} \
    --max-acu {{1000}}
```
Output:

```
{
    "DBShardGroupResourceId": "shardgroup-a6e3a0226aa243e2ac6c7a1234567890",
    "DBShardGroupIdentifier": "my-db-shard-group",
    "DBClusterIdentifier": "my-sv2-cluster",
    "MaxACU": 768.0,
    "ComputeRedundancy": 0,
    "Status": "available",
    "PubliclyAccessible": false,
    "Endpoint": "my-sv2-cluster.limitless-cekycexample.us-west-2.rds.amazonaws.com"
}
```
For more information, see [Amazon Aurora DB Clusters](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Overview.html) in the *Amazon Aurora User Guide*.
+  For API details, see [ModifyDbShardGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/modify-db-shard-group.html) in *AWS CLI Command Reference*.

## modify-db-snapshot-attribute

<a name="rds_ModifyDbSnapshotAttribute_cli_topic"></a>

The following code example shows how to use modify-db-snapshot-attribute.

AWS CLI
Example 1: To enable two AWS accounts to restore a DB snapshot
The following modify-db-snapshot-attribute example grants permission to two AWS accounts, with the identifiers 123456789111 and 123456789222, to restore the DB snapshot named mydbsnapshot.

```
aws rds modify-db-snapshot-attribute \
    --db-snapshot-identifier {{mydbsnapshot}} \
    --attribute-name {{restore}} \
    --values-to-add {"123456789111","123456789222"}
```
Output:

```
{
    "DBSnapshotAttributesResult": {
        "DBSnapshotIdentifier": "mydbsnapshot",
        "DBSnapshotAttributes": [
            {
                "AttributeName": "restore",
                "AttributeValues": [
                    "123456789111",
                    "123456789222"
                ]
            }
        ]
    }
}
```
For more information, see [Sharing a Snapshot](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ShareSnapshot.html#USER_ShareSnapshot.Sharing) in the *Amazon RDS User Guide*.
Example 2: To prevent an AWS account from restoring a DB snapshot
The following modify-db-snapshot-attribute example removes permission from a particular AWS account to restore the DB snapshot named mydbsnapshot. When specifying a single account, the account identifier can't be surrounded by quotations marks or braces.

```
aws rds modify-db-snapshot-attribute \
    --db-snapshot-identifier {{mydbsnapshot}} \
    --attribute-name {{restore}} \
    --values-to-remove {{123456789222}}
```
Output:

## modify-db-snapshot-attribute (cont. 1)

```
{
    "DBSnapshotAttributesResult": {
        "DBSnapshotIdentifier": "mydbsnapshot",
        "DBSnapshotAttributes": [
            {
                "AttributeName": "restore",
                "AttributeValues": [
                    "123456789111"
                ]
            }
        ]
    }
}
```
For more information, see [Sharing a Snapshot](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ShareSnapshot.html#USER_ShareSnapshot.Sharing) in the *Amazon RDS User Guide*.
+  For API details, see [ModifyDbSnapshotAttribute](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/modify-db-snapshot-attribute.html) in *AWS CLI Command Reference*.
