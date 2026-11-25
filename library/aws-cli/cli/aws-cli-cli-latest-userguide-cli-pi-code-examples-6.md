---
title: "Amazon RDS Performance Insights examples using AWS CLI: list-performance-analysis-reports"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_pi_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon RDS Performance Insights examples using AWS CLI: list-performance-analysis-reports."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pi-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pi-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pi-code-examples-7.md
---

# Amazon RDS Performance Insights examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_pi_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon RDS Performance Insights examples using AWS CLI: list-performance-analysis-reports.

## list-performance-analysis-reports

<a name="pi_ListPerformanceAnalysisReports_cli_topic"></a>

The following code example shows how to use list-performance-analysis-reports.

AWS CLI
To list performance analysis reports for a database
The following list-performance-analysis-reports example lists performance analysis reports for the database db-abcdefg123456789. The response lists all the reports with the report ID, status, and time period details.

```
aws pi list-performance-analysis-reports \
    --service-type {{RDS}} \
    --identifier {{db-abcdefg123456789}}
```
Output:

## list-performance-analysis-reports (cont. 1)

```
{
    "AnalysisReports": [
        {
            "Status": "Succeeded",
            "EndTime": 1680587086.584,
            "CreateTime": 1680587087.139,
            "StartTime": 1680583486.584,
            "AnalysisReportId": "report-0d99cc91c4422ee61"
        },
        {
            "Status": "Succeeded",
            "EndTime": 1681491137.914,
            "CreateTime": 1681491145.973,
            "StartTime": 1681487537.914,
            "AnalysisReportId": "report-002633115cc002233"
        },
        {
            "Status": "Succeeded",
            "EndTime": 1681493499.849,
            "CreateTime": 1681493507.762,
            "StartTime": 1681489899.849,
            "AnalysisReportId": "report-043b1e006b47246f9"
        },
        {
            "Status": "InProgress",
            "EndTime": 1682979503.0,
            "CreateTime": 1682979618.994,
            "StartTime": 1682969503.0,
            "AnalysisReportId": "report-01ad15f9b88bcbd56"
        }
    ]
}
```
For more information about performance analysis reports, see [Analyzing database performance for a period of time](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PerfInsights.UsingDashboard.AnalyzePerformanceTimePeriod.html) in the *Amazon RDS User Guide* and [Analyzing database performance for a period of time](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_PerfInsights.UsingDashboard.AnalyzePerformanceTimePeriod.html) in the *Amazon Aurora User Guide*.
+  For API details, see [ListPerformanceAnalysisReports](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pi/list-performance-analysis-reports.html) in *AWS CLI Command Reference*.

## list-tags-for-resource

<a name="pi_ListTagsForResource_cli_topic"></a>

The following code example shows how to use list-tags-for-resource.

AWS CLI
To list tags for a performance analysis report
The following list-tags-for-resource example lists tags for a performance analysis report with the report ID report-0d99cc91c4422ee61.

```
aws pi list-tags-for-resource \
    --service-type {{RDS}} \
    --resource-arn {{arn:aws:pi:us-west-2:123456789012:perf-reports/RDS/db-abcdefg123456789/report-0d99cc91c4422ee61}}
```
Output:

```
{
    "Tags": [
        {
            "Value": "test-tag",
            "Key": "name"
        }
    ]
}
```
For more information about tagging performance analysis reports, see [AWS CLI examples for Performance Insights](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PerfInsights.API.Examples.html) in the *Amazon RDS User Guide* and [AWS CLI examples for Performance Insights](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_PerfInsights.API.Examples.html) in the *Amazon Aurora User Guide*.
+  For API details, see [ListTagsForResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pi/list-tags-for-resource.html) in *AWS CLI Command Reference*.
