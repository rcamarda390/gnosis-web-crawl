---
title: "Amazon RDS Performance Insights examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_pi_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon RDS Performance Insights examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pi-code-examples-2.md
---

# Amazon RDS Performance Insights examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_pi_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon RDS Performance Insights examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Amazon RDS Performance Insights.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## create-performance-analysis-report

<a name="pi_CreatePerformanceAnalysisReport_cli_topic"></a>

The following code example shows how to use create-performance-analysis-report.

AWS CLI
To create a performance analysis report
The following create-performance-analysis-report example creates a performance analysis report with the start time 1682969503 and end time 1682979503 for the database db-abcdefg123456789.

```
aws pi create-performance-analysis-report \
    --service-type {{RDS}} \
    --identifier {{db-abcdefg123456789}} \
    --start-time {{1682969503}} \
    --end-time {{1682979503}}
```
Output:

```
{
    "AnalysisReportId": "report-0234d3ed98e28fb17"
}
```
For more information about creating performance analysis reports, see [AWS CLI examples for Performance Insights](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PerfInsights.API.Examples.html) in the *Amazon RDS User Guide* and [AWS CLI examples for Performance Insights](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_PerfInsights.API.Examples.html) in the *Amazon Aurora User Guide*.
+  For API details, see [CreatePerformanceAnalysisReport](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pi/create-performance-analysis-report.html) in *AWS CLI Command Reference*.

## delete-performance-analysis-report

<a name="pi_DeletePerformanceAnalysisReport_cli_topic"></a>

The following code example shows how to use delete-performance-analysis-report.

AWS CLI
To delete a performance analysis report
The following delete-performance-analysis-report example deletes the performance analysis report with the report ID report-0d99cc91c4422ee61.

```
aws pi delete-performance-analysis-report \
    --service-type {{RDS}} \
    --identifier {{db-abcdefg123456789}} \
    --analysis-report-id {{report-0d99cc91c4422ee61}}
```
This command produces no output.
For more information about deleting performance analysis reports, see [AWS CLI examples for Performance Insights](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PerfInsights.API.Examples.html) in the *Amazon RDS User Guide* and [AWS CLI examples for Performance Insights](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_PerfInsights.API.Examples.html) in the *Amazon Aurora User Guide*.
+  For API details, see [DeletePerformanceAnalysisReport](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pi/delete-performance-analysis-report.html) in *AWS CLI Command Reference*.

## describe-dimension-keys

<a name="pi_DescribeDimensionKeys_cli_topic"></a>

The following code example shows how to use describe-dimension-keys.

AWS CLI
Example 1: To describe dimension keys
The following describe-dimension-keys example requests the names of all wait events. The data is summarized by event name, and the aggregate values of those events over the specified time period.

```
aws pi describe-dimension-keys \
    --service-type {{RDS}} \
    --identifier {{db-LKCGOBK26374TPTDFXOIWVCPPM}} \
    --start-time {{1527026400}} \
    --end-time {{1527080400}} \
    --metric {{db.load.avg}} \
    --group-by '{{{"Group":"db.wait_event"}}}'
```
Output:
