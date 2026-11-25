---
title: "CodePipeline examples using AWS CLI: stop-pipeline-execution"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codepipeline_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodePipeline examples using AWS CLI: stop-pipeline-execution."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codepipeline-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codepipeline-code-examples-14.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codepipeline-code-examples-16.md
---

# CodePipeline examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codepipeline_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodePipeline examples using AWS CLI: stop-pipeline-execution.

## stop-pipeline-execution

<a name="codepipeline_StopPipelineExecution_cli_topic"></a>

The following code example shows how to use stop-pipeline-execution.

AWS CLI
To stop a pipeline execution
The following stop-pipeline-execution example defaults to waiting until in-progress actions finish, and then stops the pipeline. You cannot choose to stop and wait if the execution is already in a Stopping state. You can choose to stop and abandon an execution that is already in a Stopping state.

```
aws codepipeline stop-pipeline-execution \
    --pipeline-name {{MyFirstPipeline}} \
    --pipeline-execution-id {{d-EXAMPLE}} \
    --reason {{"Stopping pipeline after the build action is done"}}
```
Output:

```
{
    "pipelineExecutionId": "d-EXAMPLE"
}
```
For more information, see [Stop a pipeline execution (CLI)](https://docs.aws.amazon.com/codepipeline/latest/userguide/pipelines-stop.html#pipelines-stop-cli) in the *AWS CodePipeline User Guide*.
+  For API details, see [StopPipelineExecution](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codepipeline/stop-pipeline-execution.html) in *AWS CLI Command Reference*.

## tag-resource

<a name="codepipeline_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To tag a resource
The following tag-resource example associates a set of provided tags with a pipeline. Use this command to add or edit tags.

```
aws codepipeline tag-resource \
    --resource-arn {{arn:aws:codepipeline:us-west-2:123456789012:MyPipeline}} \
    --tags {{key=Project,value=ProjectA}} {{key=IscontainerBased,value=true}}
```
This command produces no output.
For more information, see [Add tags to a pipeline (CLI)](https://docs.aws.amazon.com/codepipeline/latest/userguide/pipelines-tag.html#pipelines-tag-add-cli) in the *AWS CodePipeline User Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codepipeline/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="codepipeline_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove AWS tags from a connections resource
The following untag-resource example removes a tag from the specified resource.

```
aws codepipeline untag-resource \
    --resource-arn {{arn:aws:codepipeline:us-west-2:123456789012:MyPipeline}} \
    --tag-keys {{Project}} {{IscontainerBased}}
```
This command produces no output.
For more information, see [Remove tags from a pipeline (CLI)](https://docs.aws.amazon.com/codepipeline/latest/userguide/pipelines-tag.html#pipelines-tag-delete-cli) in the *AWS CodePipeline User Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codepipeline/untag-resource.html) in *AWS CLI Command Reference*.

## update-pipeline

<a name="codepipeline_UpdatePipeline_cli_topic"></a>

The following code example shows how to use update-pipeline.

AWS CLI
To update the structure of a pipeline
The following update-pipeline example uses the --cli-input-json argument with a pre-defined JSON file (MyFirstPipeline.json) to update the structure of a pipeline. AWS CodePipeline recognizes the pipeline name contained in the JSON file, and then applies any changes from modified fields in the pipeline structure to update the pipeline.
Use the following guidelines when creating the pre-defined JSON file:
If you are working with a pipeline structure retrieved using the get-pipeline command, you must remove the metadata section from the pipeline structure in the JSON file (the "metadata": { } lines and the "created," "pipelineARN," and "updated" fields within).The pipeline name cannot be changed.
Run the following command to update the pipeline.

```
aws codepipeline update-pipeline \
    --cli-input-json {{file://MyFirstPipeline.json}}
```
Contents of MyFirstPipeline.json:
