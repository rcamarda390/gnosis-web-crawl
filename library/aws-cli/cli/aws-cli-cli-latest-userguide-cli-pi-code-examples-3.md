---
title: "Amazon RDS Performance Insights examples using AWS CLI: get-dimension-key-details"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_pi_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon RDS Performance Insights examples using AWS CLI: get-dimension-key-details."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pi-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pi-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pi-code-examples-4.md
---

# Amazon RDS Performance Insights examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_pi_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon RDS Performance Insights examples using AWS CLI: get-dimension-key-details.

## get-dimension-key-details

<a name="pi_GetDimensionKeyDetails_cli_topic"></a>

The following code example shows how to use get-dimension-key-details.

AWS CLI
To get details for a specified dimension group for a DB instance
The following get-dimension-key-details example retrieves the full text of a SQL statement for DB instance db-10BCD2EFGHIJ3KL4M5NO6PQRS5. The --group is db.sql, and the --group-identifier is db.sql.id. In this example, example-sql-id represents a SQL ID retrieved by using the get-resource-metrics or describe-dimension-keys operations. In this example, the dimensions details are available. Thus, Performance Insights retrieves the full text of the SQL statement, without truncating it.

```
aws pi get-dimension-key-details \
    --service-type {{RDS}} \
    --identifier {{db-10BCD2EFGHIJ3KL4M5NO6PQRS5}} \
    --group {{db.sql}} \
    --group-identifier {{example-sql-id}} \
    --requested-dimensions {{statement}}
```
Output:

```
{
    "Dimensions":[
        {
            "Value": "SELECT e.last_name, d.department_name FROM employees e, departments d WHERE e.department_id=d.department_id",
            "Dimension": "db.sql.statement",
            "Status": "AVAILABLE"
        }
    ]
}
```
For more information about dimensions in Performance Insights, see [Database load](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PerfInsights.Overview.ActiveSessions.html) in the *Amazon RDS User Guide* and [Database load](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_PerfInsights.Overview.ActiveSessions.html) in the *Amazon Aurora User Guide*.
+  For API details, see [GetDimensionKeyDetails](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pi/get-dimension-key-details.html) in *AWS CLI Command Reference*.

## get-performance-analysis-report

<a name="pi_GetPerformanceAnalysisReport_cli_topic"></a>

The following code example shows how to use get-performance-analysis-report.

AWS CLI
To get a performance analysis report
The following get-performance-analysis-report example gets the performance analysis report for the database db-abcdefg123456789 with the report ID report-0d99cc91c4422ee61. The response provides the report status, ID, time details, and insights.

```
aws pi get-performance-analysis-report \
    --service-type {{RDS}} \
    --identifier {{db-abcdefg123456789}} \
    --analysis-report-id {{report-0d99cc91c4422ee61}}
```
Output:

## get-performance-analysis-report (cont. 1)

```
{
    "AnalysisReport": {
        "Status": "Succeeded",
        "ServiceType": "RDS",
        "Identifier": "db-abcdefg123456789",
        "StartTime": 1680583486.584,
        "AnalysisReportId": "report-0d99cc91c4422ee61",
        "EndTime": 1680587086.584,
        "CreateTime": 1680587087.139,
        "Insights": [
            {
                "InsightId": "insight-12345678901234567",
                "InsightType": "HighDBLoad",
                "Context": "CAUSAL",
                "StartTime": 1680583486.584,
                "EndTime": 1680587086.584,
                "Severity": "HIGH",
                "Description": "A high severity Insight found between 04:44 to 05:44, where there was an unusually high DB load 600x above baseline. Likely performance impact."
            }
        ]
    }
}
```
For more information about performance analysis reports, see [Analyzing database performance for a period of time](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PerfInsights.UsingDashboard.AnalyzePerformanceTimePeriod.html) in the *Amazon RDS User Guide* and [Analyzing database performance for a period of time](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_PerfInsights.UsingDashboard.AnalyzePerformanceTimePeriod.html) in the *Amazon Aurora User Guide*.
+  For API details, see [GetPerformanceAnalysisReport](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pi/get-performance-analysis-report.html) in *AWS CLI Command Reference*.
