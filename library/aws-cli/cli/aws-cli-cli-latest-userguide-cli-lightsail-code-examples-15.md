---
title: "Lightsail examples using AWS CLI: create-relational-database-snapshot"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_lightsail_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Lightsail examples using AWS CLI: create-relational-database-snapshot."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples-14.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples-16.md
---

# Lightsail examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_lightsail_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Lightsail examples using AWS CLI: create-relational-database-snapshot.

## create-relational-database-snapshot

<a name="lightsail_CreateRelationalDatabaseSnapshot_cli_topic"></a>

The following code example shows how to use create-relational-database-snapshot.

AWS CLI
To create a snapshot of a managed database
The following create-relational-database-snapshot example creates a snapshot of the specified managed database.

```
aws lightsail create-relational-database-snapshot \
    --relational-database-name {{Database1}} \
    --relational-database-snapshot-name {{RelationalDatabaseSnapshot1}}
```
Output:

## create-relational-database-snapshot (cont. 1)

```
{
    "operations": [
        {
            "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "resourceName": "RelationalDatabaseSnapshot1",
            "resourceType": "RelationalDatabaseSnapshot",
            "createdAt": 1569868074.645,
            "location": {
                "availabilityZone": "all",
                "regionName": "us-west-2"
            },
            "isTerminal": false,
            "operationDetails": "Database1",
            "operationType": "CreateRelationalDatabaseSnapshot",
            "status": "Started",
            "statusChangedAt": 1569868074.645
        },
        {
            "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "resourceName": "Database1",
            "resourceType": "RelationalDatabase",
            "createdAt": 1569868074.645,
            "location": {
                "availabilityZone": "us-west-2a",
                "regionName": "us-west-2"
            },
            "isTerminal": false,
            "operationDetails": "RelationalDatabaseSnapshot1",
            "operationType": "CreateRelationalDatabaseSnapshot",
            "status": "Started",
            "statusChangedAt": 1569868074.645
        }
    ]
}
```
For more information, see [Back up your Lightsail database with snapshots](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-creating-a-database-snapshot.html) in the *Amazon Lightsail User Guide*.
+  For API details, see [CreateRelationalDatabaseSnapshot](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lightsail/create-relational-database-snapshot.html) in *AWS CLI Command Reference*.

## create-relational-database

<a name="lightsail_CreateRelationalDatabase_cli_topic"></a>

The following code example shows how to use create-relational-database.

AWS CLI
To create a managed database
The following create-relational-database example creates a managed database in the specified AWS Region and Availability Zone, using the MySQL 5.6 database engine (mysql\_5\_6), and the $15 USD standard database bundle (micro\_1\_0). The managed database is pre-populated a master user name, and is not publicly accessible.

```
aws lightsail create-relational-database \
    --relational-database-name {{Database-1}} \
    --availability-zone {{us-west-2a}} \
    --relational-database-blueprint-id {{mysql_5_6}} \
    --relational-database-bundle-id {{micro_1_0}} \
    --master-database-name {{dbmaster}} \
    --master-{{user}}name user \
    --no-publicly-accessible
```
Output:

```
{
    "operations": [
        {
            "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "resourceName": "Database-1",
            "resourceType": "RelationalDatabase",
            "createdAt": 1569450017.244,
            "location": {
                "availabilityZone": "us-west-2a",
                "regionName": "us-west-2"
            },
            "isTerminal": false,
            "operationType": "CreateRelationalDatabase",
            "status": "Started",
            "statusChangedAt": 1569450018.637
        }
    ]
}
```
For more information, see [Create a Lightsail database](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-creating-a-database.html) in the *Amazon Lightsail User Guide*.
+  For API details, see [CreateRelationalDatabase](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lightsail/create-relational-database.html) in *AWS CLI Command Reference*.
