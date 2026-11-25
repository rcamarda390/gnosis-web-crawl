---
title: "Lightsail examples using AWS CLI: delete-auto-snapshot"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_lightsail_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Lightsail examples using AWS CLI: delete-auto-snapshot."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples-15.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples-17.md
---

# Lightsail examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_lightsail_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Lightsail examples using AWS CLI: delete-auto-snapshot.

## delete-auto-snapshot

<a name="lightsail_DeleteAutoSnapshot_cli_topic"></a>

The following code example shows how to use delete-auto-snapshot.

AWS CLI
To delete an automatic snapshot
The following delete-auto-snapshot example deletes the automatic snapshot 2019-10-10 of instance WordPress-1.

```
aws lightsail delete-auto-snapshot \
    --resource-name {{WordPress-1}} \
    --date {{2019-10-10}}
```
Output:

```
{
    "operations": [
        {
            "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "resourceName": "WordPress-1",
            "resourceType": "Instance",
            "createdAt": 1571088141.501,
            "location": {
                "availabilityZone": "us-west-2",
                "regionName": "us-west-2"
            },
            "isTerminal": true,
            "operationDetails": "DeleteAutoSnapshot-2019-10-10",
            "operationType": "DeleteAutoSnapshot",
            "status": "Succeeded"
        }
    ]
}
```
For more information, see [Deleting automatic snapshots of instances or disks in Amazon Lightsail](https://lightsail.aws.amazon.com/ls/docs/en_us/articles/amazon-lightsail-deleting-automatic-snapshots) in the *Lightsail Dev Guide*.
+  For API details, see [DeleteAutoSnapshot](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lightsail/delete-auto-snapshot.html) in *AWS CLI Command Reference*.

## delete-disk-snapshot

<a name="lightsail_DeleteDiskSnapshot_cli_topic"></a>

The following code example shows how to use delete-disk-snapshot.

AWS CLI
To delete a snapshot of a block storage disk
The following delete-disk-snapshot example deletes the specified snapshot of a block storage disk.

```
aws lightsail delete-disk-snapshot \
    --disk-snapshot-name {{DiskSnapshot-1}}
```
Output:

```
{
    "operations": [
        {
            "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "resourceName": "DiskSnapshot-1",
            "resourceType": "DiskSnapshot",
            "createdAt": 1569873552.79,
            "location": {
                "availabilityZone": "all",
                "regionName": "us-west-2"
            },
            "isTerminal": true,
            "operationType": "DeleteDiskSnapshot",
            "status": "Succeeded",
            "statusChangedAt": 1569873552.79
        }
    ]
}
```
For more information, see [Delete unused Lightsail snapshots to avoid monthly charges](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-deleting-snapshots.html) in the *Amazon Lightsail User Guide*.
+  For API details, see [DeleteDiskSnapshot](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lightsail/delete-disk-snapshot.html) in *AWS CLI Command Reference*.

## delete-disk

<a name="lightsail_DeleteDisk_cli_topic"></a>

The following code example shows how to use delete-disk.

AWS CLI
To delete a block storage disk
The following delete-disk example deletes the specified block storage disk.

```
aws lightsail delete-disk \
    --disk-name {{Disk-1}}
```
Output:

```
{
    "operations": [
        {
            "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "resourceName": "Disk-1",
            "resourceType": "Disk",
            "createdAt": 1569872887.864,
            "location": {
                "availabilityZone": "us-west-2a",
                "regionName": "us-west-2"
            },
            "isTerminal": true,
            "operationType": "DeleteDisk",
            "status": "Succeeded",
            "statusChangedAt": 1569872887.864
        }
    ]
}
```
For more information, see [Detach and delete Lightsail block storage disks](https://docs.aws.amazon.com/lightsail/latest/userguide/detach-and-delete-block-storage-disks.html) in the *Amazon Lightsail User Guide*.
+  For API details, see [DeleteDisk](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lightsail/delete-disk.html) in *AWS CLI Command Reference*.
