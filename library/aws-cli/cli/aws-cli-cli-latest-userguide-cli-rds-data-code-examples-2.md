---
title: "Amazon RDS Data Service examples using AWS CLI: execute-statement"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds-data_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon RDS Data Service examples using AWS CLI: execute-statement."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-data-code-examples.md
---

# Amazon RDS Data Service examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds-data_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon RDS Data Service examples using AWS CLI: execute-statement.

## execute-statement

<a name="rds-data_ExecuteStatement_cli_topic"></a>

The following code example shows how to use execute-statement.

AWS CLI
Example 1: To execute a SQL statement that is part of a transaction
The following execute-statement example runs a SQL statement that is part of a transaction.

```
aws rds-data execute-statement \
    --resource-arn {{"arn:aws:rds:us-west-2:123456789012:cluster:mydbcluster"}} \
    --database {{"mydb"}} \
    --secret-arn {{"arn:aws:secretsmanager:us-west-2:123456789012:secret:mysecret"}} \
    --sql {{"update mytable set quantity=5 where id=201"}} \
    --transaction-id {{"ABC1234567890xyz"}}
```
Output:

```
{
    "numberOfRecordsUpdated": 1
}
```
Example 2: To execute a SQL statement with parameters
The following execute-statement example runs a SQL statement with parameters.

```
aws rds-data execute-statement \
    --resource-arn {{"arn:aws:rds:us-west-2:123456789012:cluster:mydbcluster"}} \
    --database {{"mydb"}} \
    --secret-arn {{"arn:aws:secretsmanager:us-west-2:123456789012:secret:mysecret"}} \
    --sql {{"insert into mytable values (:id, :val)"}} \
    --parameters "[{\"name\": \"id\", \"value\": {\"longValue\": 1}},{\"name\": \"val\", \"value\": {\"stringValue\": \"value1\"}}]"
```
Output:

```
{
    "numberOfRecordsUpdated": 1
}
```
For more information, see [Using the Data API for Aurora Serverless](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/data-api.html) in the *Amazon RDS User Guide*.
+  For API details, see [ExecuteStatement](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds-data/execute-statement.html) in *AWS CLI Command Reference*.

## rollback-transaction

<a name="rds-data_RollbackTransaction_cli_topic"></a>

The following code example shows how to use rollback-transaction.

AWS CLI
To roll back a SQL transaction
The following rollback-transaction example rolls back the specified SQL transaction.

```
aws rds-data rollback-transaction \
    --resource-arn {{"arn:aws:rds:us-west-2:123456789012:cluster:mydbcluster"}} \
    --secret-arn {{"arn:aws:secretsmanager:us-west-2:123456789012:secret:mysecret"}} \
    --transaction-id {{"ABC1234567890xyz"}}
```
Output:

```
{
    "transactionStatus": "Rollback Complete"
}
```
For more information, see [Using the Data API for Aurora Serverless](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/data-api.html) in the *Amazon RDS User Guide*.
+  For API details, see [RollbackTransaction](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds-data/rollback-transaction.html) in *AWS CLI Command Reference*.
