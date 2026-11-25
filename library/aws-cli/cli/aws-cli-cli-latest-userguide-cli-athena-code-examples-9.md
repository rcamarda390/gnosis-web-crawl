---
title: "Athena examples using AWS CLI: list-query-executions"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_athena_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Athena examples using AWS CLI: list-query-executions."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-athena-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-athena-code-examples-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-athena-code-examples-10.md
---

# Athena examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_athena_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Athena examples using AWS CLI: list-query-executions.

## list-query-executions

<a name="athena_ListQueryExecutions_cli_topic"></a>

The following code example shows how to use list-query-executions.

AWS CLI
To list the query IDs of the queries in a specified workgroup
The following list-query-executions example lists a maximum of ten of the query IDs in the AthenaAdmin workgroup.

```
aws athena list-query-executions \
    --work-group {{AthenaAdmin}} \
    --max-items {{10}}
```
Output:

```
{
    "QueryExecutionIds": [
        "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
        "a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
        "a1b2c3d4-5678-90ab-cdef-EXAMPLE55555",
        "a1b2c3d4-5678-90ab-cdef-EXAMPLE66666",
        "a1b2c3d4-5678-90ab-cdef-EXAMPLE77777",
        "a1b2c3d4-5678-90ab-cdef-EXAMPLE88888",
        "a1b2c3d4-5678-90ab-cdef-EXAMPLE99999"
    ]
}
```
For more information, see [Working with Query Results, Output Files, and Query History](https://docs.aws.amazon.com/athena/latest/ug/querying.html) in the *Amazon Athena User Guide*.
+  For API details, see [ListQueryExecutions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/athena/list-query-executions.html) in *AWS CLI Command Reference*.

## list-table-metadata

<a name="athena_ListTableMetadata_cli_topic"></a>

The following code example shows how to use list-table-metadata.

AWS CLI
To list the metadata for tables in the specified database of a data catalog
The following list-table-metadata example returns metadata information for a maximum of two tables in the geography database of the AwsDataCatalog data catalog.

```
aws athena list-table-metadata \
    --catalog-name {{AwsDataCatalog}} \
    --database-name {{geography}} \
    --max-items {{2}}
```
Output:
