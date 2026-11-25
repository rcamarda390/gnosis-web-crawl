---
title: "AWS Glue examples using AWS CLI: get-job"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_glue_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Glue examples using AWS CLI: get-job."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-glue-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-glue-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-glue-code-examples-8.md
---

# AWS Glue examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_glue_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Glue examples using AWS CLI: get-job.

## get-job

<a name="glue_GetJob_cli_topic"></a>

The following code example shows how to use get-job.

AWS CLI
To retrieve information about a job
The following get-job example retrieves information about a job.

```
aws glue get-job \
    --job-name {{my-testing-job}}
```
Output:

```
{
    "Job": {
        "Name": "my-testing-job",
        "Role": "Glue_DefaultRole",
        "CreatedOn": 1602805698.167,
        "LastModifiedOn": 1602805698.167,
        "ExecutionProperty": {
            "MaxConcurrentRuns": 1
        },
        "Command": {
            "Name": "gluestreaming",
            "ScriptLocation": "s3://amzn-s3-demo-bucket/Scripts/test_script.scala",
            "PythonVersion": "2"
        },
        "DefaultArguments": {
            "--class": "GlueApp",
            "--job-language": "scala"
        },
        "MaxRetries": 0,
        "AllocatedCapacity": 10,
        "MaxCapacity": 10.0,
        "GlueVersion": "1.0"
    }
}
```
For more information, see [Jobs](https://docs.aws.amazon.com/glue/latest/dg/aws-glue-api-jobs-job.html) in the *AWS Glue Developer Guide*.
+  For API details, see [GetJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/glue/get-job.html) in *AWS CLI Command Reference*.

## get-plan

<a name="glue_GetPlan_cli_topic"></a>

The following code example shows how to use get-plan.

AWS CLI
To get the generated code for mapping data from source tables to target tables
The following get-plan example retrieves the generated code for mapping columns from the data source to the data target.

```
aws glue get-plan \
    --mapping '{{[
        {
            "SourcePath":"sensorid",
            "SourceTable":"anything",
            "SourceType":"int",
            "TargetPath":"sensorid",
            "TargetTable":"anything",
            "TargetType":"int"
        },
        {
            "SourcePath":"currenttemperature",
            "SourceTable":"anything",
            "SourceType":"int",
            "TargetPath":"currenttemperature",
            "TargetTable":"anything",
            "TargetType":"int"
        },
        {
            "SourcePath":"status",
            "SourceTable":"anything",
            "SourceType":"string",
            "TargetPath":"status",
            "TargetTable":"anything",
            "TargetType":"string"
        }]}}' \
    --source '{{{
        "DatabaseName":"tempdb",
        "TableName":"s3-source"
    }}}' \
    --sinks '{{[
        {
            "DatabaseName":"tempdb",
            "TableName":"my-s3-sink"
        }]}}' \
    --language {{"scala"}} \
    --output {{"text"}}
```
Output:
