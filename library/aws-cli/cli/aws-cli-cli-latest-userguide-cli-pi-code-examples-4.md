---
title: "Amazon RDS Performance Insights examples using AWS CLI: get-resource-metadata"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_pi_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon RDS Performance Insights examples using AWS CLI: get-resource-metadata."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pi-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pi-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pi-code-examples-5.md
---

# Amazon RDS Performance Insights examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_pi_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon RDS Performance Insights examples using AWS CLI: get-resource-metadata.

## get-resource-metadata

<a name="pi_GetResourceMetadata_cli_topic"></a>

The following code example shows how to use get-resource-metadata.

AWS CLI
To get resource metadata for a database
The following get-resource-metadata example gets the resource metadata for the database db-abcdefg123456789. The response shows that SQL digest statistics are enabled.

```
aws pi get-resource-metadata \
    --service-type {{RDS}} \
    --identifier {{db-abcdefg123456789}}
```
Output:

```
{
    "Identifier": "db-abcdefg123456789",
    "Features":{
        "SQL_DIGEST_STATISTICS":{
            "Status": "ENABLED"
        }
    }
}
```
For more information about SQL statistics for Performance Insights, see [SQL statistics for Performance Insights](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/sql-statistics.html) in the *Amazon RDS User Guide* and [SQL statistics for Performance Insights](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/sql-statistics.html) in the *Amazon Aurora User Guide*.
+  For API details, see [GetResourceMetadata](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pi/get-resource-metadata.html) in *AWS CLI Command Reference*.

## get-resource-metrics

<a name="pi_GetResourceMetrics_cli_topic"></a>

The following code example shows how to use get-resource-metrics.

AWS CLI
To get resource metrics
The following get-resource-metrics example requests data points for the *db.wait\_event* dimension group, and for the *db.wait\_event.name* dimension within that group. In the response, the relevant data points are grouped by the requested dimension (*db.wait\_event.name*).

```
aws pi get-resource-metrics \
    --service-type {{RDS}} \
    --identifier {{db-LKCGOBK26374TPTDFXOIWVCPPM}} \
    --start-time {{1527026400}} \
    --end-time {{1527080400}} \
    --period-in-seconds {{300}} \
    --metric-queries {{db.load.avg}} \
    --metric-queries {{file://metric-queries.json}}
```
The arguments for --metric-queries are stored in a JSON file, metric-queries.json.
Contents of metric-queries.json:

```
[
    {
        "Metric": "db.load.avg",
        "GroupBy": {
            "Group": "db.wait_event"
        }
    }
]
```
Output:

## get-resource-metrics (cont. 1)

```
{
    "AlignedEndTime": 1.5270804E9,
    "AlignedStartTime": 1.5270264E9,
    "Identifier": "db-LKCGOBK26374TPTDFXOIWVCPPM",
    "MetricList": [
        {
            "Key": {
                "Metric": "db.load.avg"
            },
            "DataPoints": [
                {
                    "Timestamp": 1527026700.0,
                    "Value": 1.3533333333333333
                },
                {
                    "Timestamp": 1527027000.0,
                    "Value": 0.88
                }
            ]
        },
        {
            "Key": {
                "Metric": "db.load.avg",
                "Dimensions": {
                    "db.wait_event.name": "wait/synch/mutex/innodb/aurora_lock_thread_slot_futex"
                }
            },
            "DataPoints": [
                {
                    "Timestamp": 1527026700.0,
                    "Value": 0.8566666666666667
                },
                {
                    "Timestamp": 1527027000.0,
                    "Value": 0.8633333333333333
                }
            ]
        }
    ]
}
```
For more information, see [Retrieving metrics with the Performance Insights API for Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PerfInsights.API.html) in the *Amazon RDS User Guide*.
+  For API details, see [GetResourceMetrics](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pi/get-resource-metrics.html) in *AWS CLI Command Reference*.
