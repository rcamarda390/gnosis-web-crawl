---
title: "CodePipeline examples using AWS CLI: put-webhook"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codepipeline_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodePipeline examples using AWS CLI: put-webhook."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codepipeline-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codepipeline-code-examples-13.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codepipeline-code-examples-15.md
---

# CodePipeline examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codepipeline_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodePipeline examples using AWS CLI: put-webhook.

## put-webhook

<a name="codepipeline_PutWebhook_cli_topic"></a>

The following code example shows how to use put-webhook.

AWS CLI
To create a webhook
The following put-webhook example creates a webhook for a GitHub version 1 source action. After you create the webhook, you must use the register-webhook-with-third-party command to register it.

```
aws codepipeline put-webhook \
    --cli-input-json {{file://webhook_json.json}}
```
Contents of webhook_json.json:

```
{
    "webhook": {
        "name": "my-webhook",
        "targetPipeline": "pipeline_name",
        "targetAction": "source_action_name",
        "filters": [
            {
                "jsonPath": "$.ref",
                "matchEquals": "refs/heads/{Branch}"
            }
        ],
        "authentication": "GITHUB_HMAC",
        "authenticationConfiguration": {
            "SecretToken": "secret"
        }
    }
}
```
Output:

```
{
    "webhook": {
        "url": "https://webhooks.domain.com/trigger111111111EXAMPLE11111111111111111",
        "definition": {
            "authenticationConfiguration": {
                "SecretToken": "secret"
            },
            "name": "my-webhook",
            "authentication": "GITHUB_HMAC",
            "targetPipeline": "pipeline_name",
            "targetAction": "Source",
            "filters": [
                {
                    "jsonPath": "$.ref",
                    "matchEquals": "refs/heads/{Branch}"
                }
            ]
        },
        "arn": "arn:aws:codepipeline:us-west-2:123456789012:webhook:my-webhook"
    }
}
```
For more information, see [Create a webhook for a GitHub source](https://docs.aws.amazon.com/codepipeline/latest/userguide/appendix-github-oauth.html) in the *AWS CodePipeline User Guide*.
+  For API details, see [PutWebhook](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codepipeline/put-webhook.html) in *AWS CLI Command Reference*.

## retry-stage-execution

<a name="codepipeline_RetryStageExecution_cli_topic"></a>

The following code example shows how to use retry-stage-execution.

AWS CLI
To retry a failed action
The following retry-stage-execution example retries a stage that has a failed action.

```
aws codepipeline retry-stage-execution \
    --pipeline-name {{MyPipeline}} \
    --stage-name {{Deploy}} \
    --pipeline-execution-id {{b59babff-5f34-EXAMPLE}} \
    --retry-mode {{FAILED_ACTIONS}}
```
Output:

```
{
    "pipelineExecutionId": "b59babff-5f34-EXAMPLE"
}
```
For more information, see [Configuring stage retry for a failed stage or failed actions](https://docs.aws.amazon.com/codepipeline/latest/userguide/stage-retry.html#stage-retry-cli) in the *AWS CodePipeline User Guide*.
+  For API details, see [RetryStageExecution](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codepipeline/retry-stage-execution.html) in *AWS CLI Command Reference*.

## start-pipeline-execution

<a name="codepipeline_StartPipelineExecution_cli_topic"></a>

The following code example shows how to use start-pipeline-execution.

AWS CLI
To run the latest revision through a pipeline
The following start-pipeline-execution example runs the latest revision present in the source stage of a pipeline through the pipeline named "MyFirstPipeline".

```
aws codepipeline start-pipeline-execution \
    --name {{MyFirstPipeline}}
```
Output:

```
{
    "pipelineExecutionId": "3137f7cb-7cf7-EXAMPLE"
}
```
For more information, see [Start a pipeline manually](https://docs.aws.amazon.com/codepipeline/latest/userguide/pipelines-rerun-manually.html) in the *AWS CodePipeline User Guide*.
+  For API details, see [StartPipelineExecution](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codepipeline/start-pipeline-execution.html) in *AWS CLI Command Reference*.
