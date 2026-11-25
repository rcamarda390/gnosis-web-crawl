---
title: "Amazon Redshift examples using AWS CLI: modify-cluster-parameter-group"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Redshift examples using AWS CLI: modify-cluster-parameter-group."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples-27.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples-29.md
---

# Amazon Redshift examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Redshift examples using AWS CLI: modify-cluster-parameter-group.

## modify-cluster-parameter-group

<a name="redshift_ModifyClusterParameterGroup_cli_topic"></a>

The following code example shows how to use modify-cluster-parameter-group.

AWS CLI
To modify a parameter in a parameter group
The following modify-cluster-parameter-group example modifies the *wlm\_json\_configuration* parameter for workload management. It accepts the parameters from a file that contains the JSON contents shown below.

```
aws redshift modify-cluster-parameter-group \
    --parameter-group-name {{myclusterparametergroup}} \
    --parameters {{file://modify_pg.json}}
```
Contents of modify_pg.json:

```
[
    {
        "ParameterName": "wlm_json_configuration",
        "ParameterValue": "[{\"user_group\":\"example_user_group1\",\"query_group\": \"example_query_group1\", \"query_concurrency\":7},{\"query_concurrency\":5}]"
    }
]
```
Output:

```
{
    "ParameterGroupStatus": "Your parameter group has been updated but changes won't get applied until you reboot the associated Clusters.",
    "ParameterGroupName": "myclusterparametergroup"
}
```
For more information, see [Modifying a parameter group](https://docs.aws.amazon.com/redshift/latest/mgmt/parameter-group-modify.html) in the *Amazon Redshift Management Guide*.
+  For API details, see [ModifyClusterParameterGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/modify-cluster-parameter-group.html) in *AWS CLI Command Reference*.

## modify-cluster-snapshot-schedule

<a name="redshift_ModifyClusterSnapshotSchedule_cli_topic"></a>

The following code example shows how to use modify-cluster-snapshot-schedule.

AWS CLI
To modify cluster snapshot schedule
The following modify-cluster-snapshot-schedule example removes the specified snapshot schedule from the specified cluster.

```
aws redshift modify-cluster-snapshot-schedule \
    --cluster-identifier {{mycluster}} \
    --schedule-identifier {{mysnapshotschedule}} \
    --disassociate-schedule
```
This command produces no output.
For more information, see [Automated Snapshot Schedules](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-snapshots.html#automated-snapshot-schedules) in the *Amazon Redshift Cluster Management Guide*.
+  For API details, see [ModifyClusterSnapshotSchedule](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/modify-cluster-snapshot-schedule.html) in *AWS CLI Command Reference*.

## modify-cluster-snapshot

<a name="redshift_ModifyClusterSnapshot_cli_topic"></a>

The following code example shows how to use modify-cluster-snapshot.

AWS CLI
To modify cluster snapshot
The following modify-cluster-snapshot example sets the manual retention period setting for the specified cluster snapshot to value of 10 days.

```
aws redshift modify-cluster-snapshot \
    --snapshot-identifier {{mycluster-2019-11-06-16-32}} \
    --manual-snapshot-retention-period {{10}}
```
Output:
