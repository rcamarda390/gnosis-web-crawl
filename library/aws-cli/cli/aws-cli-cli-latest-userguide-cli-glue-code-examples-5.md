---
title: "AWS Glue examples using AWS CLI: get-job-run"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_glue_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Glue examples using AWS CLI: get-job-run."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-glue-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-glue-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-glue-code-examples-6.md
---

# AWS Glue examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_glue_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Glue examples using AWS CLI: get-job-run.

## get-job-run

<a name="glue_GetJobRun_cli_topic"></a>

The following code example shows how to use get-job-run.

AWS CLI
To get information about a job run
The following get-job-run example retrieves information about a job run.

```
aws glue get-job-run \
    --job-name {{"Combine legistators data"}} \
    --run-id {{jr_012e1765065050a4d94d761755e5c62538ee1aad6f17d39f527e9140cf0c9a5e}}
```
Output:

```
{
    "JobRun": {
        "Id": "jr_012e1765065050a4d94d761755e5c62538ee1aad6f17d39f527e9140cf0c9a5e",
        "Attempt": 0,
        "JobName": "Combine legistators data",
        "StartedOn": 1602873931.255,
        "LastModifiedOn": 1602874075.985,
        "CompletedOn": 1602874075.985,
        "JobRunState": "SUCCEEDED",
        "Arguments": {
            "--enable-continuous-cloudwatch-log": "true",
            "--enable-metrics": "",
            "--enable-spark-ui": "true",
            "--job-bookmark-option": "job-bookmark-enable",
            "--spark-event-logs-path": "s3://amzn-s3-demo-bucket/sparkHistoryLogs/"
        },
        "PredecessorRuns": [],
        "AllocatedCapacity": 10,
        "ExecutionTime": 117,
        "Timeout": 2880,
        "MaxCapacity": 10.0,
        "WorkerType": "G.1X",
        "NumberOfWorkers": 10,
        "LogGroupName": "/aws-glue/jobs",
        "GlueVersion": "2.0"
    }
}
```
For more information, see [Job Runs](https://docs.aws.amazon.com/glue/latest/dg/aws-glue-api-jobs-runs.html) in the *AWS Glue Developer Guide*.
+  For API details, see [GetJobRun](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/glue/get-job-run.html) in *AWS CLI Command Reference*.

## get-job-runs

<a name="glue_GetJobRuns_cli_topic"></a>

The following code example shows how to use get-job-runs.

AWS CLI
To get information about all job runs for a job
The following get-job-runs example retrieves information about job runs for a job.

```
aws glue get-job-runs \
    --job-name {{"my-testing-job"}}
```
Output:
