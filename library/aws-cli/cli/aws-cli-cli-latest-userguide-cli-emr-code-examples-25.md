---
title: "Amazon EMR examples using AWS CLI: remove-tags"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_emr_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EMR examples using AWS CLI: remove-tags."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-emr-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-emr-code-examples-24.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-emr-code-examples-26.md
---

# Amazon EMR examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_emr_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EMR examples using AWS CLI: remove-tags.

## remove-tags

<a name="emr_RemoveTags_cli_topic"></a>

The following code example shows how to use remove-tags.

AWS CLI
To remove a tag from a cluster
The following remove-tags example removes a tag with the key prod from a cluster with the cluster ID j-3SD91U2E1L2QX.

```
aws emr remove-tags \
    --resource-id {{j-3SD91U2E1L2QX}} \
    --tag-keys {{prod}}
```
This command produces no output.
For more information, see [Tag and categorize Amazon EMR cluster resources](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-plan-tags.html) in the *Amazon EMR Management Guide*.
+  For API details, see [RemoveTags](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/emr/remove-tags.html) in *AWS CLI Command Reference*.

## schedule-hbase-backup

<a name="emr_ScheduleHbaseBackup_cli_topic"></a>

The following code example shows how to use schedule-hbase-backup.

AWS CLI
Example 1: To schedule a full HBase backup
The following schedule-hbase-backup example schedules a full, consistent HBase backup to Amazon S3 every 10 hours. This command can only be used with HBase on AMI version 2.x and 3.x. The command adds an HBase backup step to the cluster and returns the ID of the step.

```
aws emr schedule-hbase-backup \
    --cluster-id {{j-XXXXXXYY}} \
    --type {{full}} \
    --dir {{s3://amzn-s3-demo-bucket/backup}} \
    --interval {{10}} \
    --unit {{hours}} \
    --start-time {{2014-04-21T05:26:10Z}} \
    --consistent
```
Output:

```
{
    "StepIds": [
        "s-1A2B3C4D5E6F7"
    ]
}
```
Example 2: To schedule an incremental HBase backup
The following schedule-hbase-backup example schedules an incremental, consistent HBase backup to Amazon S3 every 30 minutes. This command can only be used with HBase on AMI version 2.x and 3.x. The command adds an HBase backup step to the cluster and returns the ID of the step.

```
aws emr schedule-hbase-backup \
    --cluster-id {{j-XXXXXXYY}} \
    --type {{incremental}} \
    --dir {{s3://amzn-s3-demo-bucket/backup}} \
    --interval {{30}} \
    --unit {{minutes}} \
    --start-time {{2014-04-21T05:26:10Z}} \
    --consistent
```
Output:

```
{
    "StepIds": [
        "s-2B3C4D5E6F7G8"
    ]
}
```
For more information, see [HBase application specifics for earlier AMI versions of Amazon EMR](https://docs.aws.amazon.com/emr/latest/ReleaseGuide/emr-3x-hbase.html) in the *Amazon EMR Release Guide*.
+  For API details, see [ScheduleHbaseBackup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/emr/schedule-hbase-backup.html) in *AWS CLI Command Reference*.

## socks

<a name="emr_Socks_cli_topic"></a>

The following code example shows how to use socks.

AWS CLI
To open a SOCKS connection to the primary node of a cluster
The following socks example opens a socks connection with the master instance in a cluster with the cluster ID j-3SD91U2E1L2QX.

```
aws emr socks \
    --cluster-id {{j-3SD91U2E1L2QX}} \
    --key-pair-file {{~/.ssh/mykey.pem}}
```
The key pair file option takes a local path to a private key file. The command displays the ssh command that it runs and keeps the tunnel open on local port 8157 until you press Ctrl\+C.
Output:

```
ssh -o StrictHostKeyChecking=accept-new -o ServerAliveInterval=10 -ND 8157 -i /home/local/user/.ssh/mykey.pem hadoop@ec2-52-52-41-150.us-west-2.compute.amazonaws.com
Disabling Socks Tunnel.
```
For more information, see [Option 2, part 1: Set up an SSH tunnel to the primary node using dynamic port forwarding](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-ssh-tunnel.html) in the *Amazon EMR Management Guide*.
+  For API details, see [Socks](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/emr/socks.html) in *AWS CLI Command Reference*.
