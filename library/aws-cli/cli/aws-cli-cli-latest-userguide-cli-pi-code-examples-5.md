---
title: "Amazon RDS Performance Insights examples using AWS CLI: list-available-resource-dimensions"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_pi_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon RDS Performance Insights examples using AWS CLI: list-available-resource-dimensions."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pi-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pi-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pi-code-examples-6.md
---

# Amazon RDS Performance Insights examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_pi_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon RDS Performance Insights examples using AWS CLI: list-available-resource-dimensions.

## list-available-resource-dimensions

<a name="pi_ListAvailableResourceDimensions_cli_topic"></a>

The following code example shows how to use list-available-resource-dimensions.

AWS CLI
To list the dimensions that can be queried for a metric type on a DB instance
The following list-available-resource-dimensions example lists the db.load metrics you can query for the database db-abcdefg123456789.

```
aws pi list-available-resource-dimensions \
    --service-type {{RDS}} \
    --identifier {{db-abcdefg123456789}} \
    --metrics {{db.load}}
```
Output:

## list-available-resource-dimensions (cont. 1)

```
{
    "MetricDimensions": [
        {
            "Metric": "db.load",
            "Groups": [
                {
                    "Group": "db.user",
                    "Dimensions": [
                        {
                            "Identifier": "db.user.id"
                        },
                        {
                            "Identifier": "db.user.name"
                        }
                    ]
                },
                {
                    "Group": "db.sql_tokenized",
                    "Dimensions": [
                        {
                            "Identifier": "db.sql_tokenized.id"
                        },
                        {
                            "Identifier": "db.sql_tokenized.db_id"
                        },
                        {
                            "Identifier": "db.sql_tokenized.statement"
                        }
                    ]
                }
            ]
        }
    ]
}
```
For more information about dimensions in Performance Insights, see [Database load](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PerfInsights.Overview.ActiveSessions.html) in the *Amazon RDS User Guide* and [Database load](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_PerfInsights.Overview.ActiveSessions.html) in the *Amazon Aurora User Guide*.
+  For API details, see [ListAvailableResourceDimensions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pi/list-available-resource-dimensions.html) in *AWS CLI Command Reference*.

## list-available-resource-metrics

<a name="pi_ListAvailableResourceMetrics_cli_topic"></a>

The following code example shows how to use list-available-resource-metrics.

AWS CLI
To list the metrics that can be queried for a metric type on a DB instance
The following list-available-resource-metrics example lists the db.load metrics you can query for the database db-abcdefg123456789.

```
aws pi list-available-resource-metrics \
    --service-type {{RDS}} \
    --identifier {{db-abcdefg123456789}} \
    --metric-types {{"os"}} {{"db"}}
```
Output:

```
{
    "Metrics": [
        {
            "Description": "The number of virtual CPUs for the DB instance",
            "Metric": "os.general.numVCPUs",
            "Unit": "vCPUs"
        },
        {
            "Description": "Time spent reading data file blocks by backends in this instance",
            "Metric": "db.IO.read_latency",
            "Unit": "Milliseconds per block"
        }
    ]
}
```
For more information about metrics in Performance Insights, see [Database load](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PerfInsights.Overview.ActiveSessions.html) in the *Amazon RDS User Guide* and [Database load](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_PerfInsights.Overview.ActiveSessions.html) in the *Amazon Aurora User Guide*.
+  For API details, see [ListAvailableResourceMetrics](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pi/list-available-resource-metrics.html) in *AWS CLI Command Reference*.
