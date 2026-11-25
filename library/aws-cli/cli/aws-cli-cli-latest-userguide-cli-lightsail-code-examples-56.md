---
title: "Lightsail examples using AWS CLI: start-relational-database"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_lightsail_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Lightsail examples using AWS CLI: start-relational-database."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples-55.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples-57.md
---

# Lightsail examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_lightsail_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Lightsail examples using AWS CLI: start-relational-database.

## start-relational-database

<a name="lightsail_StartRelationalDatabase_cli_topic"></a>

The following code example shows how to use start-relational-database.

AWS CLI
To start a relational database
The following start-relational-database example starts the specified relational database.

```
aws lightsail start-relational-database \
    --relational-database-name {{Database-1}}
```
Output:

```
{
    "operations": [
        {
            "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "resourceName": "Database-1",
            "resourceType": "RelationalDatabase",
            "createdAt": 1571695998.822,
            "location": {
                "availabilityZone": "us-west-2a",
                "regionName": "us-west-2"
            },
            "isTerminal": false,
            "operationType": "StartRelationalDatabase",
            "status": "Started",
            "statusChangedAt": 1571695998.822
        }
    ]
}
```
For more information, see [Create and manage relational databases in Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-databases.html) in the *Amazon Lightsail User Guide*.
+  For API details, see [StartRelationalDatabase](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lightsail/start-relational-database.html) in *AWS CLI Command Reference*.

## stop-instance

<a name="lightsail_StopInstance_cli_topic"></a>

The following code example shows how to use stop-instance.

AWS CLI
To stop an instance
The following stop-instance example stops the specified instance.

```
aws lightsail stop-instance \
    --instance-name {{WordPress-1}}
```
Output:

```
{
    "operations": [
        {
            "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "resourceName": "WordPress-1",
            "resourceType": "Instance",
            "createdAt": 1571695471.134,
            "location": {
                "availabilityZone": "us-west-2a",
                "regionName": "us-west-2"
            },
            "isTerminal": false,
            "operationType": "StopInstance",
            "status": "Started",
            "statusChangedAt": 1571695471.134
        }
    ]
}
```
For more information, see [Start, stop, or reboot your Lightsail instance](https://docs.aws.amazon.com/lightsail/latest/userguide/lightsail-how-to-start-stop-or-restart-your-instance-virtual-private-server.html) in the *Amazon Lightsail User Guide*.
+  For API details, see [StopInstance](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lightsail/stop-instance.html) in *AWS CLI Command Reference*.

## stop-relational-database

<a name="lightsail_StopRelationalDatabase_cli_topic"></a>

The following code example shows how to use stop-relational-database.

AWS CLI
To stop a relational database
The following stop-relational-database example stops the specified relational database.

```
aws lightsail stop-relational-database \
    --relational-database-name {{Database-1}}
```
Output:

```
{
    "operations": [
        {
            "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "resourceName": "Database-1",
            "resourceType": "RelationalDatabase",
            "createdAt": 1571695526.29,
            "location": {
                "availabilityZone": "us-west-2a",
                "regionName": "us-west-2"
            },
            "isTerminal": false,
            "operationType": "StopRelationalDatabase",
            "status": "Started",
            "statusChangedAt": 1571695526.29
        }
    ]
}
```
For more information, see [Create and manage relational databases in Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-databases.html) in the *Amazon Lightsail User Guide*.
+  For API details, see [StopRelationalDatabase](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lightsail/stop-relational-database.html) in *AWS CLI Command Reference*.
