---
title: "AWS Data Pipeline examples using AWS CLI: list-runs (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_data-pipeline_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Data Pipeline examples using AWS CLI: list-runs (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-data-pipeline-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-data-pipeline-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-data-pipeline-code-examples-6.md
---

# AWS Data Pipeline examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_data-pipeline_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Data Pipeline examples using AWS CLI: list-runs (cont. 1).

## list-runs (cont. 1)

```
        Name                                                Scheduled Start      Status
        ID                                                  Started              Ended
----------------------------------------------------------------------------------------------------
    1.  EC2ResourceObj                                      2017-10-07T09:00:00  FINISHED
        @EC2ResourceObj_2017-10-07T09:00:00                 2017-10-07T09:00:05  2017-10-07T09:12:45

    2.  S3InputLocation                                     2017-10-07T09:00:00  FINISHED
        @S3InputLocation_2017-10-07T09:00:00                2017-10-07T09:01:10  2017-10-07T09:01:10

    3.  S3OutputLocation                                    2017-10-07T09:00:00  FINISHED
        @S3OutputLocation_2017-10-07T09:00:00               2017-10-07T09:01:10  2017-10-07T09:10:52

    4.  ShellCommandActivityObj                             2017-10-07T09:00:00  FINISHED
        @ShellCommandActivityObj_2017-10-07T09:00:00        2017-10-07T09:01:10  2017-10-07T09:10:52
```
For more information, see [Viewing Pipeline Instance Details](https://docs.aws.amazon.com/datapipeline/latest/DeveloperGuide/dp-manage-pipeline-details-console.html) in the *AWS Data Pipeline Developer Guide*.
+  For API details, see [ListRuns](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/datapipeline/list-runs.html) in *AWS CLI Command Reference*.

## put-pipeline-definition

<a name="data-pipeline_PutPipelineDefinition_cli_topic"></a>

The following code example shows how to use put-pipeline-definition.

AWS CLI
To upload a pipeline definition
The following put-pipeline-definition example uploads the specified pipeline definition to the specified pipeline.

```
aws datapipeline put-pipeline-definition \
    --pipeline-id {{df-00627471SOVYZEXAMPLE}} \
    --pipeline-definition {{file://my-pipeline-definition.json}}
```
Contents of my-pipeline-definition.json:
