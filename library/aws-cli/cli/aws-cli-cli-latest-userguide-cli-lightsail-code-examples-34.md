---
title: "Lightsail examples using AWS CLI: get-instance-port-states"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_lightsail_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Lightsail examples using AWS CLI: get-instance-port-states."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples-33.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples-35.md
---

# Lightsail examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_lightsail_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Lightsail examples using AWS CLI: get-instance-port-states.

## get-instance-port-states

<a name="lightsail_GetInstancePortStates_cli_topic"></a>

The following code example shows how to use get-instance-port-states.

AWS CLI
To get firewall information for an instance
The following get-instance-port-states example returns the firewall ports configured for instance MEAN-1.

```
aws lightsail get-instance-port-states \
    --instance-name {{MEAN-1}}
```
Output:

```
{
    "portStates": [
        {
            "fromPort": 80,
            "toPort": 80,
            "protocol": "tcp",
            "state": "open"
        },
        {
            "fromPort": 22,
            "toPort": 22,
            "protocol": "tcp",
            "state": "open"
        },
        {
            "fromPort": 443,
            "toPort": 443,
            "protocol": "tcp",
            "state": "open"
        }
    ]
}
```
For more information, see [Control instance traffic with firewalls in Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/understanding-firewall-and-port-mappings-in-amazon-lightsail.html) in the *Amazon Lightsail User Guide*.
+  For API details, see [GetInstancePortStates](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lightsail/get-instance-port-states.html) in *AWS CLI Command Reference*.

## get-instance-snapshot

<a name="lightsail_GetInstanceSnapshot_cli_topic"></a>

The following code example shows how to use get-instance-snapshot.

AWS CLI
To get information about a specified instance snapshot
The following get-instance-snapshot example displays details about the specified instance snapshot.

```
aws lightsail get-instance-snapshot \
    --instance-snapshot-name {{MEAN-1-1571419854}}
```
Output:

```
{
    "instanceSnapshot": {
        "name": "MEAN-1-1571419854",
        "arn": "arn:aws:lightsail:us-west-2:123456789012:InstanceSnapshot/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "supportCode": "6EXAMPLE3362/ami-0EXAMPLE67a73020d",
        "createdAt": 1571419891.927,
        "location": {
            "availabilityZone": "all",
            "regionName": "us-west-2"
        },
        "resourceType": "InstanceSnapshot",
        "tags": [],
        "state": "available",
        "fromAttachedDisks": [],
        "fromInstanceName": "MEAN-1",
        "fromInstanceArn": "arn:aws:lightsail:us-west-2:123456789012:Instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "fromBlueprintId": "mean",
        "fromBundleId": "medium_3_0",
        "isFromAutoSnapshot": false,
        "sizeInGb": 80
    }
}
```
For more information, see [Snapshots in Amazon Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/understanding-snapshots-in-amazon-lightsail.html) in the *Amazon Lightsail User Guide*.
+  For API details, see [GetInstanceSnapshot](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lightsail/get-instance-snapshot.html) in *AWS CLI Command Reference*.

## get-instance-snapshots

<a name="lightsail_GetInstanceSnapshots_cli_topic"></a>

The following code example shows how to use get-instance-snapshots.

AWS CLI
To get information about all of your instance snapshots
The following get-instance-snapshots example displays details about all of the instance snapshots in the configured AWS Region.

```
aws lightsail get-instance-snapshots
```
Output:
