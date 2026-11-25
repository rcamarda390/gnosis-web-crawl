---
title: "Lake Formation examples using AWS CLI: get-query-state"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_lakeformation_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Lake Formation examples using AWS CLI: get-query-state."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lakeformation-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lakeformation-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lakeformation-code-examples-9.md
---

# Lake Formation examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_lakeformation_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Lake Formation examples using AWS CLI: get-query-state.

## get-query-state

<a name="lakeformation_GetQueryState_cli_topic"></a>

The following code example shows how to use get-query-state.

AWS CLI
To retrieve state of a submitted query
The following get-query-state example returns the state of a query previously submitted.

```
aws lakeformation get-query-state \
    --query-id='a1b2c3d4-5678-90ab-cdef-EXAMPLE11111'
```
Output:

```
{
    "State": "FINISHED"
}
```
+  For API details, see [GetQueryState](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lakeformation/get-query-state.html) in *AWS CLI Command Reference*.

## get-query-statistics

<a name="lakeformation_GetQueryStatistics_cli_topic"></a>

The following code example shows how to use get-query-statistics.

AWS CLI
To retrieve query statistics
The following get-query-statistics example retrieves statistics on the planning and execution of a query.

```
aws lakeformation get-query-statistics \
    --query-id='a1b2c3d4-5678-90ab-cdef-EXAMPLE11111'
```
Output:

```
{
    "ExecutionStatistics": {
        "AverageExecutionTimeMillis": 0,
        "DataScannedBytes": 0,
        "WorkUnitsExecutedCount": 0
    },
    "PlanningStatistics": {
        "EstimatedDataToScanBytes": 43235,
        "PlanningTimeMillis": 2377,
        "QueueTimeMillis": 440,
        "WorkUnitsGeneratedCount": 1
    },
    "QuerySubmissionTime": "2022-08-11T02:14:38.641870+00:00"
}
```
+  For API details, see [GetQueryStatistics](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lakeformation/get-query-statistics.html) in *AWS CLI Command Reference*.

## get-table-objects

<a name="lakeformation_GetTableObjects_cli_topic"></a>

The following code example shows how to use get-table-objects.

AWS CLI
To list objects of governed table
The following get-table-objects example returns the set of Amazon S3 objects that make up the specified governed table.

```
aws lakeformation get-table-objects \
    --cli-input-json {{file://input.json}}
```
Contents of input.json:

```
{
    "CatalogId": "123456789012",
    "DatabaseName": "tpc",
    "TableName": "dl_tpc_household_demographics_gov",
    "QueryAsOfTime": "2022-08-10T15:00:00"
}
```
Output:

```
{
    "Objects": [{
        "PartitionValues": [],
        "Objects": [{
            "Uri": "s3://amzn-s3-demo-bucket/target/dl_tpc_household_demographics_gov/run-unnamed-1-part-block-0-r-00000-snappy-ff26b17504414fe88b302cd795eabd00.parquet",
            "ETag": "12345b1fc50a316b149b4e1f21a73800",
            "Size": 43235
        }]
    }]
}
```
+  For API details, see [GetTableObjects](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lakeformation/get-table-objects.html) in *AWS CLI Command Reference*.

## get-work-unit-results

<a name="lakeformation_GetWorkUnitResults_cli_topic"></a>

The following code example shows how to use get-work-unit-results.

AWS CLI
To retrieve work units of given query
The following get-work-unit-results example returns the work units resulting from the query.

```
aws lakeformation get-work-unit-results \
    --query-id='a1b2c3d4-5678-9{{0}}ab-cdef-EXAMPLE11111' \
    --work-unit-id '0' \
    --work-unit-token '{{B2fMSdmQXe9umX8Ux8XCo4=}}' {{outfile}}
```
This command produces no output. The results are saved to the file outfile.
+  For API details, see [GetWorkUnitResults](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lakeformation/get-work-unit-results.html) in *AWS CLI Command Reference*.
