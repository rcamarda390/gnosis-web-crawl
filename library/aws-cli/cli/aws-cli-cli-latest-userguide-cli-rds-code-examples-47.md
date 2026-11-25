---
title: "Amazon RDS examples using AWS CLI: describe-db-log-files"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon RDS examples using AWS CLI: describe-db-log-files."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-46.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-48.md
---

# Amazon RDS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon RDS examples using AWS CLI: describe-db-log-files.

## describe-db-log-files

<a name="rds_DescribeDbLogFiles_cli_topic"></a>

The following code example shows how to use describe-db-log-files.

AWS CLI
To describe the log files for a DB instance
The following describe-db-log-files example retrieves details about the log files for the specified DB instance.

```
aws rds describe-db-log-files \
    --db-instance-identifier {{test-instance}}
```
Output:

```
{
    "DescribeDBLogFiles": [
        {
            "Size": 0,
            "LastWritten": 1533060000000,
            "LogFileName": "error/mysql-error-running.log"
        },
        {
            "Size": 2683,
            "LastWritten": 1532994300000,
            "LogFileName": "error/mysql-error-running.log.0"
        },
        {
            "Size": 107,
            "LastWritten": 1533057300000,
            "LogFileName": "error/mysql-error-running.log.18"
        },
        {
            "Size": 13105,
            "LastWritten": 1532991000000,
            "LogFileName": "error/mysql-error-running.log.23"
        },
        {
            "Size": 0,
            "LastWritten": 1533061200000,
            "LogFileName": "error/mysql-error.log"
        },
        {
            "Size": 3519,
            "LastWritten": 1532989252000,
            "LogFileName": "mysqlUpgrade"
        }
    ]
}
```
For more information, see [Viewing and listing database log files](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_LogAccess.Procedural.Viewing.html) in the *Amazon RDS User Guide*.
+  For API details, see [DescribeDbLogFiles](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/describe-db-log-files.html) in *AWS CLI Command Reference*.

## describe-db-major-engine-versions

<a name="rds_DescribeDbMajorEngineVersions_cli_topic"></a>

The following code example shows how to use describe-db-major-engine-versions.

AWS CLI
To describe the lifecycle support dates for a major engine version
The following describe-db-major-engine-versions example retrieves the standard and extended support dates for major engine version 17 of RDS for PostgreSQL.

```
aws rds describe-db-major-engine-versions \
    --engine {{postgres}} \
    --major-engine-version {{17}}
```
Output:

```
{
    "DBMajorEngineVersions": [
        {
            "Engine": "postgres",
            "MajorEngineVersion": "17",
            "SupportedEngineLifecycles": [
                {
                    "LifecycleSupportName": "open-source-rds-standard-support",
                    "LifecycleSupportStartDate": "2024-11-14T00:00:00+00:00",
                    "LifecycleSupportEndDate": "2030-02-28T23:59:59.999000+00:00"
                },
                {
                    "LifecycleSupportName": "open-source-rds-extended-support",
                    "LifecycleSupportStartDate": "2030-03-01T00:00:00+00:00",
                    "LifecycleSupportEndDate": "2033-02-28T23:59:59.999000+00:00"
                }
            ]
        }
    ]
}
```
For more information, see [Viewing support dates for engine versions in Amazon RDS Extended Support](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/extended-support-viewing-support-dates.html) in the *Amazon RDS User Guide*.
+  For API details, see [DescribeDbMajorEngineVersions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/describe-db-major-engine-versions.html) in *AWS CLI Command Reference*.
