---
title: "AWS Data Pipeline examples using AWS CLI: deactivate-pipeline"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_data-pipeline_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Data Pipeline examples using AWS CLI: deactivate-pipeline."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-data-pipeline-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-data-pipeline-code-examples-3.md
---

# AWS Data Pipeline examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_data-pipeline_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Data Pipeline examples using AWS CLI: deactivate-pipeline.

## deactivate-pipeline

<a name="data-pipeline_DeactivatePipeline_cli_topic"></a>

The following code example shows how to use deactivate-pipeline.

AWS CLI
To deactivate a pipeline
The following deactivate-pipeline example deactivates the specified pipeline.

```
aws datapipeline deactivate-pipeline \
    --pipeline-id {{df-00627471SOVYZEXAMPLE}}
```
This command produces no output.
To deactivate the pipeline only after all running activities finish, use the following command.

```
aws datapipeline deactivate-pipeline \
    --pipeline-id {{df-00627471SOVYZEXAMPLE}} \
    --no-cancel-active
```
For more information, see [Deactivating Your Pipeline](https://docs.aws.amazon.com/datapipeline/latest/DeveloperGuide/dp-deactivate-pipeline.html) in the *AWS Data Pipeline Developer Guide*.
+  For API details, see [DeactivatePipeline](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/datapipeline/deactivate-pipeline.html) in *AWS CLI Command Reference*.

## delete-pipeline

<a name="data-pipeline_DeletePipeline_cli_topic"></a>

The following code example shows how to use delete-pipeline.

AWS CLI
To delete a pipeline
The following delete-pipeline example deletes the specified pipeline.

```
aws datapipeline delete-pipeline \
    --pipeline-id {{df-00627471SOVYZEXAMPLE}}
```
This command produces no output.
For more information, see [Deleting Your Pipeline](https://docs.aws.amazon.com/datapipeline/latest/DeveloperGuide/dp-manage-pipeline-delete-console.html) in the *AWS Data Pipeline Developer Guide*.
+  For API details, see [DeletePipeline](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/datapipeline/delete-pipeline.html) in *AWS CLI Command Reference*.

## describe-pipelines

<a name="data-pipeline_DescribePipelines_cli_topic"></a>

The following code example shows how to use describe-pipelines.

AWS CLI
To describe your pipelines
The following describe-pipelines example describes the specified pipeline.

```
aws datapipeline describe-pipelines \
    --pipeline-ids {{df-00627471SOVYZEXAMPLE}}
```
Output:

## describe-pipelines (cont. 1)

```
{
    "pipelineDescriptionList": [
        {
            "fields": [
                {
                    "stringValue": "PENDING",
                    "key": "@pipelineState"
                },
                {
                    "stringValue": "my-pipeline",
                    "key": "name"
                },
                {
                    "stringValue": "2015-04-07T16:05:58",
                    "key": "@creationTime"
                },
                {
                    "stringValue": "df-00627471SOVYZEXAMPLE",
                    "key": "@id"
                },
                {
                    "stringValue": "123456789012",
                    "key": "pipelineCreator"
                },
                {
                    "stringValue": "PIPELINE",
                    "key": "@sphere"
                },
                {
                    "stringValue": "123456789012",
                    "key": "@userId"
                },
                {
                    "stringValue": "123456789012",
                    "key": "@accountId"
                },
                {
                    "stringValue": "my-pipeline-token",
                    "key": "uniqueId"
                }
            ],
            "pipelineId": "df-00627471SOVYZEXAMPLE",
            "name": "my-pipeline",
            "tags": []
        }
    ]
}
```
For more information, see [Working with pipelines](https://docs.aws.amazon.com/datapipeline/latest/DeveloperGuide/dp-managing-pipeline.html) in the *AWS Data Pipeline Developer Guide*.
+  For API details, see [DescribePipelines](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/datapipeline/describe-pipelines.html) in *AWS CLI Command Reference*.
