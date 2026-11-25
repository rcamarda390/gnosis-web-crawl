---
title: "Amazon Comprehend examples using AWS CLI: delete-endpoint"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_comprehend_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Comprehend examples using AWS CLI: delete-endpoint."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehend-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehend-code-examples-10.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehend-code-examples-12.md
---

# Amazon Comprehend examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_comprehend_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Comprehend examples using AWS CLI: delete-endpoint.

## delete-endpoint

<a name="comprehend_DeleteEndpoint_cli_topic"></a>

The following code example shows how to use delete-endpoint.

AWS CLI
To delete an endpoint for a custom model
The following delete-endpoint example deletes a model-specific endpoint. All endpoints must be deleted in order for the model to be deleted.

```
aws comprehend delete-endpoint \
    --endpoint-arn {{arn:aws:comprehend:us-west-2:123456789012:document-classifier-endpoint/example-classifier-endpoint-1}}
```
This command produces no output.
For more information, see [Managing Amazon Comprehend endpoints](https://docs.aws.amazon.com/comprehend/latest/dg/manage-endpoints.html) in the *Amazon Comprehend Developer Guide*.
+  For API details, see [DeleteEndpoint](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehend/delete-endpoint.html) in *AWS CLI Command Reference*.

## delete-entity-recognizer

<a name="comprehend_DeleteEntityRecognizer_cli_topic"></a>

The following code example shows how to use delete-entity-recognizer.

AWS CLI
To delete a custom entity recognizer model
The following delete-entity-recognizer example deletes a custom entity recognizer model.

```
aws comprehend delete-entity-recognizer \
    --entity-recognizer-arn {{arn:aws:comprehend:us-west-2:123456789012:entity-recognizer/example-entity-recognizer-1}}
```
This command produces no output.
For more information, see [Managing Amazon Comprehend endpoints](https://docs.aws.amazon.com/comprehend/latest/dg/manage-endpoints.html) in the *Amazon Comprehend Developer Guide*.
+  For API details, see [DeleteEntityRecognizer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehend/delete-entity-recognizer.html) in *AWS CLI Command Reference*.

## delete-flywheel

<a name="comprehend_DeleteFlywheel_cli_topic"></a>

The following code example shows how to use delete-flywheel.

AWS CLI
To delete a flywheel
The following delete-flywheel example deletes a flywheel. The data lake or the model associated with the flywheel is not deleted.

```
aws comprehend delete-flywheel \
    --flywheel-arn {{arn:aws:comprehend:us-west-2:123456789012:flywheel/example-flywheel-1}}
```
This command produces no output.
For more information, see [Flywheel overview](https://docs.aws.amazon.com/comprehend/latest/dg/flywheels-about.html) in the *Amazon Comprehend Developer Guide*.
+  For API details, see [DeleteFlywheel](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehend/delete-flywheel.html) in *AWS CLI Command Reference*.

## delete-resource-policy

<a name="comprehend_DeleteResourcePolicy_cli_topic"></a>

The following code example shows how to use delete-resource-policy.

AWS CLI
To delete a resource-based policy
The following delete-resource-policy example deletes a resource-based policy from an Amazon Comprehend resource.

```
aws comprehend delete-resource-policy \
    --resource-arn {{arn:aws:comprehend:us-west-2:123456789012:document-classifier/example-classifier-1/version/1}}
```
This command produces no output.
For more information, see [Copying custom models between AWS accounts](https://docs.aws.amazon.com/comprehend/latest/dg/custom-copy.html) in the *Amazon Comprehend Developer Guide*.
+  For API details, see [DeleteResourcePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehend/delete-resource-policy.html) in *AWS CLI Command Reference*.
