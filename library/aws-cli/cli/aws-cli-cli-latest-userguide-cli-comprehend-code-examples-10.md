---
title: "Amazon Comprehend examples using AWS CLI: create-entity-recognizer"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_comprehend_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Comprehend examples using AWS CLI: create-entity-recognizer."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehend-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehend-code-examples-9.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehend-code-examples-11.md
---

# Amazon Comprehend examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_comprehend_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Comprehend examples using AWS CLI: create-entity-recognizer.

## create-entity-recognizer

<a name="comprehend_CreateEntityRecognizer_cli_topic"></a>

The following code example shows how to use create-entity-recognizer.

AWS CLI
To create a custom entity recognizer
The following create-entity-recognizer example begins the training process for a custom entity recognizer model. This example uses a CSV file containing training documents, raw_text.csv, and a CSV entity list, entity_list.csv to train the model. entity-list.csv contains the following columns: text and type.

```
aws comprehend create-entity-recognizer \
    --recognizer-name {{example-entity-recognizer}} \
    --data-access-role-arn {{arn:aws:iam::123456789012:role/service-role/AmazonComprehendServiceRole-example-role}} \
    --input-data-config {{"EntityTypes=[{Type=DEVICE}],Documents={S3Uri=s3://amzn-s3-demo-bucket/trainingdata/raw_text.csv},EntityList={S3Uri=s3://amzn-s3-demo-bucket/trainingdata/entity_list.csv}"}} \
    --language-code {{en}}
```
Output:

```
{
    "EntityRecognizerArn": "arn:aws:comprehend:us-west-2:123456789012:example-entity-recognizer/entityrecognizer1"
}
```
For more information, see [Custom entity recognition](https://docs.aws.amazon.com/comprehend/latest/dg/custom-entity-recognition.html) in the *Amazon Comprehend Developer Guide*.
+  For API details, see [CreateEntityRecognizer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehend/create-entity-recognizer.html) in *AWS CLI Command Reference*.

## create-flywheel

<a name="comprehend_CreateFlywheel_cli_topic"></a>

The following code example shows how to use create-flywheel.

AWS CLI
To create a flywheel
The following create-flywheel example creates a flywheel to orchestrate the ongoing training of either a document classification or entity recognition model. The flywheel in this example is created to manage an existing trained model specified by the --active-model-arn tag. When the flywheel is created, a data lake is created at the --input-data-lake tag.

```
aws comprehend create-flywheel \
    --flywheel-name {{example-flywheel}} \
    --active-model-arn {{arn:aws:comprehend:us-west-2:123456789012:document-classifier/example-model/version/1}} \
    --data-access-role-arn {{arn:aws:iam::123456789012:role/service-role/AmazonComprehendServiceRole-example-role}} \
    --data-lake-s3-uri {{"s3://amzn-s3-demo-bucket"}}
```
Output:

```
{
    "FlywheelArn": "arn:aws:comprehend:us-west-2:123456789012:flywheel/example-flywheel"
}
```
For more information, see [Flywheel overview](https://docs.aws.amazon.com/comprehend/latest/dg/flywheels-about.html) in the *Amazon Comprehend Developer Guide*.
+  For API details, see [CreateFlywheel](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehend/create-flywheel.html) in *AWS CLI Command Reference*.

## delete-document-classifier

<a name="comprehend_DeleteDocumentClassifier_cli_topic"></a>

The following code example shows how to use delete-document-classifier.

AWS CLI
To delete a custom document classifier
The following delete-document-classifier example deletes a custom document classifier model.

```
aws comprehend delete-document-classifier \
    --document-classifier-arn {{arn:aws:comprehend:us-west-2:123456789012:document-classifier/example-classifier-1}}
```
This command produces no output.
For more information, see [Managing Amazon Comprehend endpoints](https://docs.aws.amazon.com/comprehend/latest/dg/manage-endpoints.html) in the *Amazon Comprehend Developer Guide*.
+  For API details, see [DeleteDocumentClassifier](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehend/delete-document-classifier.html) in *AWS CLI Command Reference*.
