---
title: "Amazon Comprehend examples using AWS CLI: stop-training-entity-recognizer"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_comprehend_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Comprehend examples using AWS CLI: stop-training-entity-recognizer."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehend-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehend-code-examples-58.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehend-code-examples-60.md
---

# Amazon Comprehend examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_comprehend_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Comprehend examples using AWS CLI: stop-training-entity-recognizer.

## stop-training-entity-recognizer

<a name="comprehend_StopTrainingEntityRecognizer_cli_topic"></a>

The following code example shows how to use stop-training-entity-recognizer.

AWS CLI
To stop the training of an entity recognizer model
The following stop-training-entity-recognizer example stops the training of an entity recognizer model while in-progress.

```
aws comprehend stop-training-entity-recognizer \
    --entity-recognizer-arn {{"arn:aws:comprehend:us-west-2:123456789012:entity-recognizer/examplerecognizer1"}}
```
This command produces no output.
For more information, see [Creating and managing custom models](https://docs.aws.amazon.com/comprehend/latest/dg/manage-models.html) in the *Amazon Comprehend Developer Guide*.
+  For API details, see [StopTrainingEntityRecognizer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehend/stop-training-entity-recognizer.html) in *AWS CLI Command Reference*.

## tag-resource

<a name="comprehend_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
Example 1: To tag a resource
The following tag-resource example adds a single tag to an Amazon Comprehend resource.

```
aws comprehend tag-resource \
    --resource-arn {{arn:aws:comprehend:us-west-2:123456789012:document-classifier/example-classifier/version/1}} \
    --tags {{Key=Location,Value=Seattle}}
```
This command produces no output.
For more information, see [Tagging your resources](https://docs.aws.amazon.com/comprehend/latest/dg/tagging.html) in the *Amazon Comprehend Developer Guide*.
Example 2: To add multiple tags to a resource
The following tag-resource example adds multiple tags to an Amazon Comprehend resource.

```
aws comprehend tag-resource \
    --resource-arn {{"arn:aws:comprehend:us-west-2:123456789012:document-classifier/example-classifier/version/1"}} \
    --tags {{Key=location,Value=Seattle}} {{Key=Department,Value=Finance}}
```
This command produces no output.
For more information, see [Tagging your resources](https://docs.aws.amazon.com/comprehend/latest/dg/tagging.html) in the *Amazon Comprehend Developer Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehend/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="comprehend_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
Example 1: To remove a single tag from a resource
The following untag-resource example removes a single tag from an Amazon Comprehend resource.

```
aws comprehend untag-resource \
    --resource-arn {{arn:aws:comprehend:us-west-2:123456789012:document-classifier/example-classifier/version/1}} \
    --tag-keys {{Location}}
```
This command produces no output.
For more information, see [Tagging your resources](https://docs.aws.amazon.com/comprehend/latest/dg/tagging.html) in the *Amazon Comprehend Developer Guide*.
Example 2: To remove multiple tags from a resource
The following untag-resource example removes multiple tags from an Amazon Comprehend resource.

```
aws comprehend untag-resource \
    --resource-arn {{arn:aws:comprehend:us-west-2:123456789012:document-classifier/example-classifier/version/1}} \
    --tag-keys {{Location}} {{Department}}
```
This command produces no output.
For more information, see [Tagging your resources](https://docs.aws.amazon.com/comprehend/latest/dg/tagging.html) in the *Amazon Comprehend Developer Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehend/untag-resource.html) in *AWS CLI Command Reference*.
