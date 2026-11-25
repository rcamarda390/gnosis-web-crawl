---
title: "Lightsail examples using AWS CLI: get-relational-database-events"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_lightsail_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Lightsail examples using AWS CLI: get-relational-database-events."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples-45.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples-47.md
---

# Lightsail examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_lightsail_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Lightsail examples using AWS CLI: get-relational-database-events.

## get-relational-database-events

<a name="lightsail_GetRelationalDatabaseEvents_cli_topic"></a>

The following code example shows how to use get-relational-database-events.

AWS CLI
To get the events for a relational database
The following get-relational-database-events example displays details about events in the last 17 hours (1020 minutes) for the specified relational database.

```
aws lightsail get-relational-database-events \
    --relational-database-name {{Database-1}} \
    --duration-in-minutes {{1020}}
```
Output:

```
{
    "relationalDatabaseEvents": [
        {
            "resource": "Database-1",
            "createdAt": 1571654146.553,
            "message": "Backing up Relational Database",
            "eventCategories": [
                "backup"
            ]
        },
        {
            "resource": "Database-1",
            "createdAt": 1571654249.98,
            "message": "Finished Relational Database backup",
            "eventCategories": [
                "backup"
            ]
        }
    ]
}
```
For more information, see [Create and manage relational databases in Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-databases.html) in the *Amazon Lightsail User Guide*.
+  For API details, see [GetRelationalDatabaseEvents](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lightsail/get-relational-database-events.html) in *AWS CLI Command Reference*.

## get-relational-database-log-events

<a name="lightsail_GetRelationalDatabaseLogEvents_cli_topic"></a>

The following code example shows how to use get-relational-database-log-events.

AWS CLI
To get log events for a relational database
The following get-relational-database-log-events example displays details about the specified log between 1570733176 and 1571597176 for relational database Database1. The information returned is configured to start from head.
We recommend that you use a unix time converter to identify the start and end times.

```
aws lightsail get-relational-database-log-events \
    --relational-database-name {{Database1}} \
    --log-stream-name {{error}} \
    --start-from-head \
    --start-time {{1570733176}} \
    --end-time {{1571597176}}
```
Output:
