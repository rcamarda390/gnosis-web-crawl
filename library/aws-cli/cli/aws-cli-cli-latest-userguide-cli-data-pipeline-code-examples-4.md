---
title: "AWS Data Pipeline examples using AWS CLI: list-pipelines"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_data-pipeline_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Data Pipeline examples using AWS CLI: list-pipelines."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-data-pipeline-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-data-pipeline-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-data-pipeline-code-examples-5.md
---

# AWS Data Pipeline examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_data-pipeline_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Data Pipeline examples using AWS CLI: list-pipelines.

## list-pipelines

<a name="data-pipeline_ListPipelines_cli_topic"></a>

The following code example shows how to use list-pipelines.

AWS CLI
To list your pipelines
The following list-pipelines example lists your pipelines.

```
aws datapipeline list-pipelines
```
Output:

```
{
    "pipelineIdList": [
        {
            "id": "df-00627471SOVYZEXAMPLE",
            "name": "my-pipeline"
        },
        {
            "id": "df-09028963KNVMREXAMPLE",
            "name": "ImportDDB"
        },
        {
            "id": "df-0870198233ZYVEXAMPLE",
            "name": "CrossRegionDDB"
        },
        {
            "id": "df-00189603TB4MZEXAMPLE",
            "name": "CopyRedshift"
        }
    ]
}
```
For more information, see [Viewing Your Pipelines](https://docs.aws.amazon.com/datapipeline/latest/DeveloperGuide/dp-list-pipelines.html) in the *AWS Data Pipeline Developer Guide*.
+  For API details, see [ListPipelines](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/datapipeline/list-pipelines.html) in *AWS CLI Command Reference*.

## list-runs

<a name="data-pipeline_ListRuns_cli_topic"></a>

The following code example shows how to use list-runs.

AWS CLI
Example 1: To list your pipeline runs
The following list-runs example lists the runs for the specified pipeline.

```
aws datapipeline list-runs \
    --pipeline-id {{df-00627471SOVYZEXAMPLE}}
```
Output:

```
    Name                       Scheduled Start        Status                     ID                                              Started                Ended
    -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------
1.  EC2ResourceObj             2015-04-12T17:33:02    CREATING                   @EC2ResourceObj_2015-04-12T17:33:02             2015-04-12T17:33:10
2.  S3InputLocation            2015-04-12T17:33:02    FINISHED                   @S3InputLocation_2015-04-12T17:33:02            2015-04-12T17:33:09    2015-04-12T17:33:09
3.  S3OutputLocation           2015-04-12T17:33:02    WAITING_ON_DEPENDENCIES    @S3OutputLocation_2015-04-12T17:33:02           2015-04-12T17:33:09
4.  ShellCommandActivityObj    2015-04-12T17:33:02    WAITING_FOR_RUNNER         @ShellCommandActivityObj_2015-04-12T17:33:02    2015-04-12T17:33:09
```
For more information, see [Interpreting Pipeline Status Details](https://docs.aws.amazon.com/datapipeline/latest/DeveloperGuide/dp-pipeline-status.html) in the *AWS Data Pipeline Developer Guide*.
Example 2: To list the pipeline runs between the specified dates
The following list-runs example uses the --start-interval to specify the dates to include in the output.

```
aws datapipeline list-runs \
    --pipeline-id {{df-01434553B58A2SHZUKO5}} \
    --start-interval {{2017-10-07T00:00:00,2017-10-08T00:00:00}}
```
Output:
