---
title: "Athena examples using AWS CLI: start-query-execution"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_athena_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Athena examples using AWS CLI: start-query-execution."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-athena-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-athena-code-examples-11.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-athena-code-examples-13.md
---

# Athena examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_athena_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Athena examples using AWS CLI: start-query-execution.

## start-query-execution

<a name="athena_StartQueryExecution_cli_topic"></a>

The following code example shows how to use start-query-execution.

AWS CLI
Example 1: To run a query in a workgroup on the specified table in the specified database and data catalog
The following start-query-execution example uses the AthenaAdmin workgroup to run a query on the cloudfront_logs table in the cflogsdatabase in the AwsDataCatalog data catalog.

```
aws athena start-query-execution \
    --query-string {{"select date, location, browser, uri, status from cloudfront_logs where method = 'GET' and status = 200 and location like 'SFO%' limit 10"}} \
    --work-group {{"AthenaAdmin"}} \
    --query-execution-context {{Database=cflogsdatabase,Catalog=AwsDataCatalog}}
```
Output:

```
{
    "QueryExecutionId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Running SQL Queries Using Amazon Athena](https://docs.aws.amazon.com/athena/latest/ug/querying-athena-tables.html) in the *Amazon Athena User Guide*.
Example 2: To run a query that uses a specified workgroup to create a database in the specified data catalog
The following start-query-execution example uses the AthenaAdmin workgroup to create the database newdb in the default data catalog AwsDataCatalog.

```
aws athena start-query-execution \
    --query-string {{"create database if not exists newdb"}} \
    --work-group {{"AthenaAdmin"}}
```
Output:

```
{
    "QueryExecutionId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
}
```
For more information, see [Running SQL Queries Using Amazon Athena](https://docs.aws.amazon.com/athena/latest/ug/querying-athena-tables.html) in the *Amazon Athena User Guide*.
Example 3: To run a query that creates a view on a table in the specified database and data catalog
The following start-query-execution example uses a SELECT statement on the cloudfront_logs table in the cflogsdatabase to create the view cf10.

## start-query-execution (cont. 1)

```
aws athena start-query-execution \
    --query-string  {{"CREATE OR REPLACE VIEW cf10 AS SELECT * FROM cloudfront_logs limit 10"}} \
    --query-execution-context {{Database=cflogsdatabase}}
```
Output:

```
{
    "QueryExecutionId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333"
}
```
For more information, see [Running SQL Queries Using Amazon Athena](https://docs.aws.amazon.com/athena/latest/ug/querying-athena-tables.html) in the *Amazon Athena User Guide*.
+  For API details, see [StartQueryExecution](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/athena/start-query-execution.html) in *AWS CLI Command Reference*.

## stop-query-execution

<a name="athena_StopQueryExecution_cli_topic"></a>

The following code example shows how to use stop-query-execution.

AWS CLI
To stop a running query
The following stop-query-execution example stops the query that has the specified query ID.

```
aws athena stop-query-execution \
    --query-execution-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output.
For more information, see [Running SQL Queries Using Amazon Athena](https://docs.aws.amazon.com/athena/latest/ug/querying-athena-tables.html) in the *Amazon Athena User Guide*.
+  For API details, see [StopQueryExecution](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/athena/stop-query-execution.html) in *AWS CLI Command Reference*.
