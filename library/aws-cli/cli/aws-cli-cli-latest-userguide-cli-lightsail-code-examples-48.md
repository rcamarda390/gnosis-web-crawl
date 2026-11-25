---
title: "Lightsail examples using AWS CLI: get-relational-database-master-user-password"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_lightsail_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Lightsail examples using AWS CLI: get-relational-database-master-user-password."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples-47.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples-49.md
---

# Lightsail examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_lightsail_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Lightsail examples using AWS CLI: get-relational-database-master-user-password.

## get-relational-database-master-user-password

<a name="lightsail_GetRelationalDatabaseMasterUserPassword_cli_topic"></a>

The following code example shows how to use get-relational-database-master-user-password.

AWS CLI
To get the master user password for a relational database
The following get-relational-database-master-user-password example returns information about the master user password for the specified relational database.

```
aws lightsail get-relational-database-master-user-password \
    --relational-database-name {{Database-1}}
```
Output:

```
{
    "masterUserPassword": "VEXAMPLEec.9qvx,_t<)Wkf)kwboM,>2",
    "createdAt": 1571259453.959
}
```
For more information, see [Change your Lightsail database password](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-managing-database-password.html) in the *Amazon Lightsail User Guide*.
+  For API details, see [GetRelationalDatabaseMasterUserPassword](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lightsail/get-relational-database-master-user-password.html) in *AWS CLI Command Reference*.

## get-relational-database-metric-data

<a name="lightsail_GetRelationalDatabaseMetricData_cli_topic"></a>

The following code example shows how to use get-relational-database-metric-data.

AWS CLI
To get metric data for a relational database
The following get-relational-database-metric-data example returns the count sum of the metric DatabaseConnections over the period of 24 hours (86400 seconds) between 1570733176 and 1571597176 for relational database Database1.
We recommend that you use a unix time converter to identify the start and end times.

```
aws lightsail get-relational-database-metric-data \
    --relational-database-name {{Database1}} \
    --metric-name {{DatabaseConnections}} \
    --period {{86400}} \
    --start-time {{1570733176}} \
    --end-time {{1571597176}} \
    --unit {{Count}} \
    --statistics {{Sum}}
```
Output:

## get-relational-database-metric-data (cont. 1)

```
{
    "metricName": "DatabaseConnections",
    "metricData": [
        {
            "sum": 1.0,
            "timestamp": 1571510760.0,
            "unit": "Count"
        },
        {
            "sum": 1.0,
            "timestamp": 1570733160.0,
            "unit": "Count"
        },
        {
            "sum": 1.0,
            "timestamp": 1570992360.0,
            "unit": "Count"
        },
        {
            "sum": 0.0,
            "timestamp": 1571251560.0,
            "unit": "Count"
        },
        {
            "sum": 721.0,
            "timestamp": 1570819560.0,
            "unit": "Count"
        },
        {
            "sum": 1.0,
            "timestamp": 1571078760.0,
            "unit": "Count"
        },
        {
            "sum": 2.0,
            "timestamp": 1571337960.0,
            "unit": "Count"
        },
        {
            "sum": 684.0,
            "timestamp": 1570905960.0,
            "unit": "Count"
        },
        {
            "sum": 0.0,
            "timestamp": 1571165160.0,
            "unit": "Count"
        },
        {
            "sum": 1.0,
            "timestamp": 1571424360.0,
            "unit": "Count"
        }
    ]
}
```
For more information, see [Monitor Lightsail database performance metrics](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-viewing-database-health-metrics.html) in the *Amazon Lightsail User Guide*.
+  For API details, see [GetRelationalDatabaseMetricData](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lightsail/get-relational-database-metric-data.html) in *AWS CLI Command Reference*.

## get-relational-database-parameters

<a name="lightsail_GetRelationalDatabaseParameters_cli_topic"></a>

The following code example shows how to use get-relational-database-parameters.

AWS CLI
To get parameters for a relational database
The following get-relational-database-parameters example returns information about all of the available parameters for the specified relational database.

```
aws lightsail get-relational-database-parameters \
    --relational-database-name {{Database-1}}
```
Output:
