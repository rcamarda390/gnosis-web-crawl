---
title: "AWS Data Pipeline examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_data-pipeline_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Data Pipeline examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-data-pipeline-code-examples-2.md
---

# AWS Data Pipeline examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_data-pipeline_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Data Pipeline examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with AWS Data Pipeline.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## activate-pipeline

<a name="data-pipeline_ActivatePipeline_cli_topic"></a>

The following code example shows how to use activate-pipeline.

AWS CLI
To activate a pipeline
The following activate-pipeline example activates the specified pipeline.

```
aws datapipeline activate-pipeline \
    --pipeline-id {{df-00627471SOVYZEXAMPLE}}
```
This command produces no output.
To activate the pipeline at a specific date and time, use the following command.

```
aws datapipeline activate-pipeline \
    --pipeline-id {{df-00627471SOVYZEXAMPLE}} \
    --start-timestamp {{2015-04-07T00:00:00Z}}
```
For more information, see [Working with pipelines](https://docs.aws.amazon.com/datapipeline/latest/DeveloperGuide/dp-managing-pipeline.html) in the *AWS Data Pipeline Developer Guide*.
+  For API details, see [ActivatePipeline](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/datapipeline/activate-pipeline.html) in *AWS CLI Command Reference*.

## add-tags

<a name="data-pipeline_AddTags_cli_topic"></a>

The following code example shows how to use add-tags.

AWS CLI
To add a tag to a pipeline
The following add-tags example adds the specified tag to the specified pipeline.

```
aws datapipeline add-tags \
    --pipeline-id {{df-00627471SOVYZEXAMPLE}} \
    --tags {{key=environment,value=production}} {{key=owner,value=sales}}
```
This command produces no output.
To view the tags, use the describe-pipelines command. For example, the tags added in the example command appear as follows in the output for describe-pipelines:

```
{
    ...
        "tags": [
            {
                "value": "production",
                "key": "environment"
            },
            {
                "value": "sales",
                "key": "owner"
            }
        ]
    ...
}
```
For more information, see [Tagging Your Pipeline](https://docs.aws.amazon.com/datapipeline/latest/DeveloperGuide/dp-adding-tags.html) in the *AWS Data Pipeline Developer Guide*.
+  For API details, see [AddTags](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/datapipeline/add-tags.html) in *AWS CLI Command Reference*.

## create-pipeline

<a name="data-pipeline_CreatePipeline_cli_topic"></a>

The following code example shows how to use create-pipeline.

AWS CLI
To create a pipeline
The following create-pipeline example creates a pipeline.

```
aws datapipeline create-pipeline \
    --name {{my-pipeline}} \
    --unique-id {{my-pipeline-token}}
```
Output:

```
{
    "pipelineId": "df-00627471SOVYZEXAMPLE"
}
```
For more information, see [Creating a pipeline](https://docs.aws.amazon.com/datapipeline/latest/DeveloperGuide/dp-creating-pipelines.html) in the *AWS Data Pipeline Developer Guide*.
+  For API details, see [CreatePipeline](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/datapipeline/create-pipeline.html) in *AWS CLI Command Reference*.
