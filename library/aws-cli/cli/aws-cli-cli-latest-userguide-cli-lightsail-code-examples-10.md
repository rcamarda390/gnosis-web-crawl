---
title: "Lightsail examples using AWS CLI: create-instances-from-snapshot"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_lightsail_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Lightsail examples using AWS CLI: create-instances-from-snapshot."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples-9.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples-11.md
---

# Lightsail examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_lightsail_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Lightsail examples using AWS CLI: create-instances-from-snapshot.

## create-instances-from-snapshot

<a name="lightsail_CreateInstancesFromSnapshot_cli_topic"></a>

The following code example shows how to use create-instances-from-snapshot.

AWS CLI
To create an instance from a snapshot
The following create-instances-from-snapshot example creates an instance from the specified instance snapshot, in the specified AWS Region and Availability Zone, using the $12 USD bundle.
Note: The bundle that you specify must be equal to or greater in specifications than the bundle of the original source instance used to create the snapshot.

```
aws lightsail create-instances-from-snapshot \
    --instance-snapshot-name {{WordPress-1-1569866208}} \
    --instance-names {{WordPress-2}} \
    --availability-zone {{us-west-2a}} \
    --bundle-id {{small_3_0}}
```
Output:

```
{
    "operations": [
        {
            "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "resourceName": "WordPress-2",
            "resourceType": "Instance",
            "createdAt": 1569865914.908,
            "location": {
                "availabilityZone": "us-west-2a",
                "regionName": "us-west-2"
            },
            "isTerminal": false,
            "operationType": "CreateInstancesFromSnapshot",
            "status": "Started",
            "statusChangedAt": 1569865914.908
        }
    ]
}
```
For more information, see [Create Lightsail instances from snapshots](https://docs.aws.amazon.com/lightsail/latest/userguide/lightsail-how-to-create-instance-from-snapshot.html) in the *Amazon Lightsail User Guide*.
+  For API details, see [CreateInstancesFromSnapshot](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lightsail/create-instances-from-snapshot.html) in *AWS CLI Command Reference*.

## create-instances

<a name="lightsail_CreateInstances_cli_topic"></a>

The following code example shows how to use create-instances.

AWS CLI
Example 1: To create a single instance
The following create-instances example creates an instance in the specified AWS Region and Availability Zone, using the WordPress blueprint, and the $5.00 USD bundle.

```
aws lightsail create-instances \
    --instance-names {{Instance-1}} \
    --availability-zone {{us-west-2a}} \
    --blueprint-id {{wordpress}} \
    --bundle-id {{nano_3_0}}
```
Output:

```
{
    "operations": [
        {
            "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "resourceName": "Instance-1",
            "resourceType": "Instance",
            "createdAt": 1569447986.061,
            "location": {
                "availabilityZone": "us-west-2a",
                "regionName": "us-west-2"
            },
            "isTerminal": false,
            "operationType": "CreateInstance",
            "status": "Started",
            "statusChangedAt": 1569447986.061
        }
    ]
}
```
For more information, see [Create a Lightsail instance](https://docs.aws.amazon.com/lightsail/latest/userguide/how-to-create-amazon-lightsail-instance-virtual-private-server-vps.html) in the *Amazon Lightsail User Guide*.
Example 2: To create multiple instances at one time
The following create-instances example creates three instances in the specified AWS Region and Availability Zone, using the WordPress blueprint, and the $5.00 USD bundle.

```
aws lightsail create-instances \
    --instance-names {"Instance1","Instance2","Instance3"} \
    --availability-zone {{us-west-2a}} \
    --blueprint-id {{wordpress}} \
    --bundle-id {{nano_3_0}}
```
Output:
