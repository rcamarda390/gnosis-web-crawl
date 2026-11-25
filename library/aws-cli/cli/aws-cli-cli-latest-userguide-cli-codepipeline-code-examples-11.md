---
title: "CodePipeline examples using AWS CLI: list-pipeline-executions"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codepipeline_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodePipeline examples using AWS CLI: list-pipeline-executions."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codepipeline-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codepipeline-code-examples-10.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codepipeline-code-examples-12.md
---

# CodePipeline examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codepipeline_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodePipeline examples using AWS CLI: list-pipeline-executions.

## list-pipeline-executions

<a name="codepipeline_ListPipelineExecutions_cli_topic"></a>

The following code example shows how to use list-pipeline-executions.

AWS CLI
To view pipeline execution history
The following list-pipeline-executions example shows the pipeline execution history for a pipeline in your AWS account.

```
aws codepipeline list-pipeline-executions \
    --pipeline-name {{MyPipeline}}
```
Output:

```
{
    "pipelineExecutionSummaries": [
        {
            "lastUpdateTime": 1496380678.648,
            "pipelineExecutionId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "startTime": 1496380258.243,
            "status": "Succeeded"
        },
        {
            "lastUpdateTime": 1496591045.634,
            "pipelineExecutionId": "3137f7cb-8d494hj4-039j-d84l-d7eu3EXAMPLE",
            "startTime": 1496590401.222,
            "status": "Succeeded"
        },
        {
            "lastUpdateTime": 1496946071.6456,
            "pipelineExecutionId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "startTime": 1496945471.5645,
            "status": "Succeeded"
        }
    ]
}
```
For more information, see [View execution history](https://docs.aws.amazon.com/codepipeline/latest/userguide/pipelines-view-cli.html) in the *AWS CodePipeline User Guide*.
+  For API details, see [ListPipelineExecutions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codepipeline/list-pipeline-executions.html) in *AWS CLI Command Reference*.

## list-pipelines

<a name="codepipeline_ListPipelines_cli_topic"></a>

The following code example shows how to use list-pipelines.

AWS CLI
To view a list of pipelines
The following list-pipelines example lists all AWS CodePipeline pipelines associated with the user's AWS account.

```
aws codepipeline list-pipelines
```
Output:

```
{
    "pipelines": [
        {
            "updated": 1439504274.641,
            "version": 1,
            "name": "MyFirstPipeline",
            "created": 1439504274.641
        },
        {
            "updated": 1436461837.992,
            "version": 2,
            "name": "MySecondPipeline",
            "created": 1436460801.381
        }
    ]
}
```
For more information, see [View pipeline details and history (CLI)](https://docs.aws.amazon.com/codepipeline/latest/userguide/pipelines-view-cli.html) in the *AWS CodePipeline User Guide*.
+  For API details, see [ListPipelines](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codepipeline/list-pipelines.html) in *AWS CLI Command Reference*.

## list-tags-for-resource

<a name="codepipeline_ListTagsForResource_cli_topic"></a>

The following code example shows how to use list-tags-for-resource.

AWS CLI
To list tags
The following list-tags-for-resource example retrieves a list of all tags attached to the specified pipeline resource.

```
aws codepipeline list-tags-for-resource \
    --resource-arn {{arn:aws:codepipeline:us-west-2:123456789012:MyPipeline}}
```
Output:

```
{
    "tags": [
        {
            "key": "Project",
            "value": "ProjectA"
        },
        {
            "key": "IscontainerBased",
            "value": "true"
        }
    ]
}
```
For more information, see [View tags for a pipeline (CLI)](https://docs.aws.amazon.com/codepipeline/latest/userguide/pipelines-tag.html#pipelines-tag-list-cli) in the *AWS CodePipeline User Guide*.
+  For API details, see [ListTagsForResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codepipeline/list-tags-for-resource.html) in *AWS CLI Command Reference*.
