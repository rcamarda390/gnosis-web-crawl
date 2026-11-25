---
title: "Amazon Redshift examples using AWS CLI: create-hsm-configuration"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Redshift examples using AWS CLI: create-hsm-configuration."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples-8.md
---

# Amazon Redshift examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Redshift examples using AWS CLI: create-hsm-configuration.

## create-hsm-configuration

<a name="redshift_CreateHsmConfiguration_cli_topic"></a>

The following code example shows how to use create-hsm-configuration.

AWS CLI
To create an HSM configuration
The following create-hsm-configuration example creates the specified HSM configuration that contains information required by a cluster to store and use database encryption keys in a hardware security module (HSM).

```
aws redshift create-hsm-configuration \
    --hsm-configuration-identifier {{myhsmconnection}} \
    --description {{"My HSM connection"}} \
    --hsm-ip-address {{192.0.2.09}} \
    --hsm-partition-name {{myhsmpartition}} \
    --hsm-partition-password {{A1b2c3d4}} \
    --hsm-server-public-certificate {{myhsmclientcert}}
```
Output:

```
{
    "HsmConfiguration": {
        "HsmConfigurationIdentifier": "myhsmconnection",
        "Description": "My HSM connection",
        "HsmIpAddress": "192.0.2.09",
        "HsmPartitionName": "myhsmpartition",
        "Tags": []
    }
}
```
For more information, see [Amazon Redshift database encryption](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-db-encryption.html) in the *Amazon Redshift Management Guide*.
+  For API details, see [CreateHsmConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/create-hsm-configuration.html) in *AWS CLI Command Reference*.

## create-snapshot-copy-grant

<a name="redshift_CreateSnapshotCopyGrant_cli_topic"></a>

The following code example shows how to use create-snapshot-copy-grant.

AWS CLI
To create a snapshot copy grant
The following create-snapshot-copy-grant example creates a snapshot copy grant and encrypts copied snapshots in a destination AWS Region.

```
aws redshift create-snapshot-copy-grant \
    --snapshot-copy-grant-name {{mysnapshotcopygrantname}}
```
Output:

```
{
    "SnapshotCopyGrant": {
        "SnapshotCopyGrantName": "mysnapshotcopygrantname",
        "KmsKeyId": "arn:aws:kms:us-west-2:123456789012:key/bPxRfih3yCo8nvbEXAMPLEKEY",
        "Tags": []
    }
}
```
For more information, see [Amazon Redshift Database Encryption](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-db-encryption.html) in the *Amazon Redshift Cluster Management Guide*.
+  For API details, see [CreateSnapshotCopyGrant](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/create-snapshot-copy-grant.html) in *AWS CLI Command Reference*.

## create-snapshot-schedule

<a name="redshift_CreateSnapshotSchedule_cli_topic"></a>

The following code example shows how to use create-snapshot-schedule.

AWS CLI
To create snapshot schedule
The following create-snapshot-schedule example creates a snapshot schedule with the specified description and a rate of every 12 hours.

```
aws redshift create-snapshot-schedule \
    --schedule-definitions {{"rate(12 hours)"}} \
    --schedule-identifier {{mysnapshotschedule}} \
    --schedule-description {{"My schedule description"}}
```
Output:

```
{
    "ScheduleDefinitions": [
        "rate(12 hours)"
    ],
    "ScheduleIdentifier": "mysnapshotschedule",
    "ScheduleDescription": "My schedule description",
    "Tags": []
}
```
For more information, see [Automated Snapshot Schedules](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-snapshots.html#automated-snapshot-schedules) in the *Amazon Redshift Cluster Management Guide*.
+  For API details, see [CreateSnapshotSchedule](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/create-snapshot-schedule.html) in *AWS CLI Command Reference*.
