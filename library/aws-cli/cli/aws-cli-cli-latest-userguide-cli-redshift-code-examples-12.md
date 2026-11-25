---
title: "Amazon Redshift examples using AWS CLI: delete-snapshot-schedule"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Redshift examples using AWS CLI: delete-snapshot-schedule."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples-11.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples-13.md
---

# Amazon Redshift examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Redshift examples using AWS CLI: delete-snapshot-schedule.

## delete-snapshot-schedule

<a name="redshift_DeleteSnapshotSchedule_cli_topic"></a>

The following code example shows how to use delete-snapshot-schedule.

AWS CLI
To delete snapshot schedule
The following delete-snapshot-schedule example deletes the specified snapshot schedule. You must disassociate clusters before deleting the schedule.

```
aws redshift delete-snapshot-schedule \
    --schedule-identifier {{mysnapshotschedule}}
```
This command produces no output.
For more information, see [Automated Snapshot Schedules](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-snapshots.html#automated-snapshot-schedules) in the *Amazon Redshift Cluster Management Guide*.
+  For API details, see [DeleteSnapshotSchedule](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/delete-snapshot-schedule.html) in *AWS CLI Command Reference*.

## delete-tags

<a name="redshift_DeleteTags_cli_topic"></a>

The following code example shows how to use delete-tags.

AWS CLI
To delete tags from a cluster
The following delete-tags example deletes the tags with the specified key names from the specified cluster.

```
aws redshift delete-tags \
    --resource-name {{arn:aws:redshift:us-west-2:123456789012:cluster:mycluster}} \
    --tag-keys {{"clustertagkey"}} {{"clustertagvalue"}}
```
This command produces no output.
For more information, see [Tagging Resources in Amazon Redshift](https://docs.aws.amazon.com/redshift/latest/mgmt/amazon-redshift-tagging.html) in the *Amazon Redshift Cluster Management Guide*.
+  For API details, see [DeleteTags](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/delete-tags.html) in *AWS CLI Command Reference*.

## describe-account-attributes

<a name="redshift_DescribeAccountAttributes_cli_topic"></a>

The following code example shows how to use describe-account-attributes.

AWS CLI
To describe attributes of an AWS account
The following describe-account-attributes example displays the attributes attached to the calling AWS account.

```
aws redshift describe-account-attributes
```
Output:

```
{
    "AccountAttributes": [
        {
            "AttributeName": "max-defer-maintenance-duration",
            "AttributeValues": [
                {
                    "AttributeValue": "45"
                }
            ]
        }
    ]
}
```
For more information, see [Considerations for using Amazon Redshift provisioned clusters](https://docs.aws.amazon.com/redshift/latest/mgmt/managing-cluster-considerations.html) in the *Amazon Redshift Management Guide*.
+  For API details, see [DescribeAccountAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/describe-account-attributes.html) in *AWS CLI Command Reference*.

## describe-cluster-db-revisions

<a name="redshift_DescribeClusterDbRevisions_cli_topic"></a>

The following code example shows how to use describe-cluster-db-revisions.

AWS CLI
To describe DB revisions for a cluster
The following describe-cluster-db-revisions example displays the details of an array of ClusterDbRevision objects for the specified cluster.

```
aws redshift describe-cluster-db-revisions \
    --cluster-identifier {{mycluster}}
```
Output:

```
{
    "ClusterDbRevisions": [
        {
            "ClusterIdentifier": "mycluster",
            "CurrentDatabaseRevision": "11420",
            "DatabaseRevisionReleaseDate": "2019-11-22T16:43:49.597Z",
            "RevisionTargets": []
        }
    ]
}
```
For more information, see [Cluster versions for Amazon Redshift](https://docs.aws.amazon.com/redshift/latest/mgmt/cluster-versions.html) in the *Amazon Redshift Management Guide*.
+  For API details, see [DescribeClusterDbRevisions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/describe-cluster-db-revisions.html) in *AWS CLI Command Reference*.
