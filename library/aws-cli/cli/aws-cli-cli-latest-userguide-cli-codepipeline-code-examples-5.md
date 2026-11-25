---
title: "CodePipeline examples using AWS CLI: delete-pipeline"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codepipeline_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodePipeline examples using AWS CLI: delete-pipeline."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codepipeline-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codepipeline-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codepipeline-code-examples-6.md
---

# CodePipeline examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codepipeline_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodePipeline examples using AWS CLI: delete-pipeline.

## delete-pipeline

<a name="codepipeline_DeletePipeline_cli_topic"></a>

The following code example shows how to use delete-pipeline.

AWS CLI
To delete a pipeline
The following delete-pipeline example deletes a pipeline named MySecondPipeline from AWS CodePipeline. Use the list-pipelines command to view a list of pipelines associated with your AWS account.

```
aws codepipeline delete-pipeline \
    --name {{MySecondPipeline}}
```
This command produces no output.
For more information, see [Delete a pipeline in CodePipeline](https://docs.aws.amazon.com/codepipeline/latest/userguide/pipelines-delete.html) in the *AWS CodePipeline User Guide*.
+  For API details, see [DeletePipeline](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codepipeline/delete-pipeline.html) in *AWS CLI Command Reference*.

## delete-webhook

<a name="codepipeline_DeleteWebhook_cli_topic"></a>

The following code example shows how to use delete-webhook.

AWS CLI
To delete a webhook
The following delete-webhook example deletes a webhook for a GitHub version 1 source action. You must use the deregister-webhook-with-third-party command to deregister the webhook before you delete it.

```
aws codepipeline delete-webhook \
    --name {{my-webhook}}
```
This command produces no output.
For more information, see [Delete the webhook for your GitHub source](https://docs.aws.amazon.com/codepipeline/latest/userguide/appendix-github-oauth.html) in the *AWS CodePipeline User Guide*.
+  For API details, see [DeleteWebhook](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codepipeline/delete-webhook.html) in *AWS CLI Command Reference*.

## deregister-webhook-with-third-party

<a name="codepipeline_DeregisterWebhookWithThirdParty_cli_topic"></a>

The following code example shows how to use deregister-webhook-with-third-party.

AWS CLI
To deregister a webhook
The following deregister-webhook-with-third-party example deletes a webhook for a GitHub version 1 source action. You must deregister the webhook before you delete it.

```
aws codepipeline deregister-webhook-with-third-party \
    --webhook-name {{my-webhook}}
```
This command produces no output.
For more information, see [Delete the webhook for your GitHub source](https://docs.aws.amazon.com/codepipeline/latest/userguide/appendix-github-oauth.html) in the *AWS CodePipeline User Guide*.
+  For API details, see [DeregisterWebhookWithThirdParty](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codepipeline/deregister-webhook-with-third-party.html) in *AWS CLI Command Reference*.

## disable-stage-transition

<a name="codepipeline_DisableStageTransition_cli_topic"></a>

The following code example shows how to use disable-stage-transition.

AWS CLI
To disable a transition to a stage in a pipeline
The following disable-stage-transition example disables transitions into the Beta stage of the MyFirstPipeline pipeline in AWS CodePipeline.

```
aws codepipeline disable-stage-transition \
    --pipeline-name {{MyFirstPipeline}} \
    --stage-name {{Beta}}  \
    --transition-type {{Inbound}} \
    --reason {{"An example reason"}}
```
This command produces no output.
For more information, see [Working with stage transitions in CodePipeline](https://docs.aws.amazon.com/codepipeline/latest/userguide/transitions.html) in the *AWS CodePipeline User Guide*.
+  For API details, see [DisableStageTransition](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codepipeline/disable-stage-transition.html) in *AWS CLI Command Reference*.
