---
title: "Lightsail examples using AWS CLI: get-disk-snapshot"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_lightsail_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Lightsail examples using AWS CLI: get-disk-snapshot."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples-25.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples-27.md
---

# Lightsail examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_lightsail_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Lightsail examples using AWS CLI: get-disk-snapshot.

## get-disk-snapshot

<a name="lightsail_GetDiskSnapshot_cli_topic"></a>

The following code example shows how to use get-disk-snapshot.

AWS CLI
To get information about a disk snapshot
The following get-disk-snapshot example displays details about the disk snapshot Disk-1-1566839161.

```
aws lightsail get-disk-snapshot \
    --disk-snapshot-name {{Disk-1-1566839161}}
```
Output:

```
{
    "diskSnapshot": {
        "name": "Disk-1-1566839161",
        "arn": "arn:aws:lightsail:us-west-2:123456789012:DiskSnapshot/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "supportCode": "6EXAMPLE3362/snap-0EXAMPLE06100d09",
        "createdAt": 1566839163.749,
        "location": {
            "availabilityZone": "all",
            "regionName": "us-west-2"
        },
        "resourceType": "DiskSnapshot",
        "tags": [],
        "sizeInGb": 8,
        "state": "completed",
        "progress": "100%",
        "fromDiskName": "Disk-1",
        "fromDiskArn": "arn:aws:lightsail:us-west-2:123456789012:Disk/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "isFromAutoSnapshot": false
    }
}
```
For more information, see [Create Lightsail block storage disk snapshots for backup or baseline](https://docs.aws.amazon.com/lightsail/latest/userguide/create-block-storage-disk-snapshot.html) in the *Amazon Lightsail User Guide*.
+  For API details, see [GetDiskSnapshot](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lightsail/get-disk-snapshot.html) in *AWS CLI Command Reference*.

## get-disk-snapshots

<a name="lightsail_GetDiskSnapshots_cli_topic"></a>

The following code example shows how to use get-disk-snapshots.

AWS CLI
To get information about all disk snapshots
The following get-disk-snapshots example displays details about all of the disk snapshots in the configured AWS Region.

```
aws lightsail get-disk-snapshots
```
Output:

## get-disk-snapshots (cont. 1)

```
{
    "diskSnapshots": [
        {
            "name": "Disk-2-1571090588",
            "arn": "arn:aws:lightsail:us-west-2:123456789012:DiskSnapshot/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "supportCode": "6EXAMPLE3362/snap-0EXAMPLE1ca192a4",
            "createdAt": 1571090591.226,
            "location": {
                "availabilityZone": "all",
                "regionName": "us-west-2"
            },
            "resourceType": "DiskSnapshot",
            "tags": [],
            "sizeInGb": 8,
            "state": "completed",
            "progress": "100%",
            "fromDiskName": "Disk-2",
            "fromDiskArn": "arn:aws:lightsail:us-west-2:123456789012:Disk/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "isFromAutoSnapshot": false
        },
        {
            "name": "Disk-1-1566839161",
            "arn": "arn:aws:lightsail:us-west-2:123456789012:DiskSnapshot/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "supportCode": "6EXAMPLE3362/snap-0EXAMPLEe06100d09",
            "createdAt": 1566839163.749,
            "location": {
                "availabilityZone": "all",
                "regionName": "us-west-2"
            },
            "resourceType": "DiskSnapshot",
            "tags": [],
            "sizeInGb": 8,
            "state": "completed",
            "progress": "100%",
            "fromDiskName": "Disk-1",
            "fromDiskArn": "arn:aws:lightsail:us-west-2:123456789012:Disk/a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
            "isFromAutoSnapshot": false
        }
    ]
}
```
For more information, see [Create Lightsail block storage disk snapshots for backup or baseline](https://docs.aws.amazon.com/lightsail/latest/userguide/create-block-storage-disk-snapshot.html) in the *Amazon Lightsail User Guide*.
+  For API details, see [GetDiskSnapshots](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lightsail/get-disk-snapshots.html) in *AWS CLI Command Reference*.
