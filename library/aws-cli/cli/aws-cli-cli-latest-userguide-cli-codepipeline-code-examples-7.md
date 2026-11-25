---
title: "CodePipeline examples using AWS CLI: get-job-details (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codepipeline_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodePipeline examples using AWS CLI: get-job-details (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codepipeline-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codepipeline-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codepipeline-code-examples-8.md
---

# CodePipeline examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codepipeline_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodePipeline examples using AWS CLI: get-job-details (cont. 2).

## get-job-details (cont. 2)

For more information, see [Create and add a custom action in CodePipeline](https://docs.aws.amazon.com/codepipeline/latest/userguide/actions-create-custom-action.html) in the *AWS CodePipeline User Guide*.
+  For API details, see [GetJobDetails](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codepipeline/get-job-details.html) in *AWS CLI Command Reference*.

## get-pipeline-state

<a name="codepipeline_GetPipelineState_cli_topic"></a>

The following code example shows how to use get-pipeline-state.

AWS CLI
To get information about the state of a pipeline
The following get-pipeline-state example returns the most recent state of a pipeline named MyFirstPipeline.

```
aws codepipeline get-pipeline-state \
    --name {{MyFirstPipeline}}
```
Output:

## get-pipeline-state (cont. 1)

```
{
    "created": 1446137312.204,
    "pipelineName": "MyFirstPipeline",
    "pipelineVersion": 1,
    "stageStates": [
        {
            "actionStates": [
                {
                    "actionName": "Source",
                    "entityUrl": "https://console.aws.amazon.com/s3/home?#",
                    "latestExecution": {
                        "lastStatusChange": 1446137358.328,
                        "status": "Succeeded"
                    }
                }
            ],
            "stageName": "Source"
        },
        {
            "actionStates": [
                {
                    "actionName": "CodePipelineDemoFleet",
                    "entityUrl": "https://console.aws.amazon.com/codedeploy/home?#/applications/CodePipelineDemoApplication/deployment-groups/CodePipelineDemoFleet",
                    "latestExecution": {
                        "externalExecutionId": "d-EXAMPLE",
                        "externalExecutionUrl": "https://console.aws.amazon.com/codedeploy/home?#/deployments/d-EXAMPLE",
                        "lastStatusChange": 1446137493.131,
                        "status": "Succeeded",
                        "summary": "Deployment Succeeded"
                    }
                }
            ],
            "inboundTransitionState": {
                "enabled": true
            },
            "stageName": "Beta"
        }
    ],
    "updated": 1446137312.204
}
```
For more information, see [View pipeline details and history (CLI)](https://docs.aws.amazon.com/codepipeline/latest/userguide/pipelines-view-cli.html) in the *AWS CodePipeline User Guide*.
+  For API details, see [GetPipelineState](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codepipeline/get-pipeline-state.html) in *AWS CLI Command Reference*.

## get-pipeline

<a name="codepipeline_GetPipeline_cli_topic"></a>

The following code example shows how to use get-pipeline.

AWS CLI
To view the structure of a pipeline
The following get-pipeline example returns the structure of a pipeline named MyFirstPipeline.

```
aws codepipeline get-pipeline \
    --name {{MyFirstPipeline}}
```
Output:
