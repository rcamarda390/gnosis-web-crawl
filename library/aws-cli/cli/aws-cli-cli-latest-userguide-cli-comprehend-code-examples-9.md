---
title: "Amazon Comprehend examples using AWS CLI: create-dataset"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_comprehend_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Comprehend examples using AWS CLI: create-dataset."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehend-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehend-code-examples-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehend-code-examples-10.md
---

# Amazon Comprehend examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_comprehend_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Comprehend examples using AWS CLI: create-dataset.

## create-dataset

<a name="comprehend_CreateDataset_cli_topic"></a>

The following code example shows how to use create-dataset.

AWS CLI
To create a flywheel dataset
The following create-dataset example creates a dataset for a flywheel. This dataset will be used as additional training data as specified by the --dataset-type tag.

```
aws comprehend create-dataset \
    --flywheel-arn {{arn:aws:comprehend:us-west-2:123456789012:flywheel/flywheel-entity}} \
    --dataset-name {{example-dataset}} \
    --dataset-type {{"TRAIN"}} \
    --input-data-config {{file://inputConfig.json}}
```
Contents of file://inputConfig.json:

```
{
    "DataFormat": "COMPREHEND_CSV",
    "DocumentClassifierInputDataConfig": {
        "S3Uri": "s3://amzn-s3-demo-bucket/training-data.csv"
    }
}
```
Output:

```
{
    "DatasetArn": "arn:aws:comprehend:us-west-2:123456789012:flywheel/flywheel-entity/dataset/example-dataset"
}
```
For more information, see [Flywheel overview](https://docs.aws.amazon.com/comprehend/latest/dg/flywheels-about.html) in the *Amazon Comprehend Developer Guide*.
+  For API details, see [CreateDataset](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehend/create-dataset.html) in *AWS CLI Command Reference*.

## create-document-classifier

<a name="comprehend_CreateDocumentClassifier_cli_topic"></a>

The following code example shows how to use create-document-classifier.

AWS CLI
To create a document classifier to categorize documents
The following create-document-classifier example begins the training process for a document classifier model. The training data file, training.csv, is located at the --input-data-config tag. training.csv is a two column document where the labels, or, classifications are provided in the first column and the documents are provided in the second column.

```
aws comprehend create-document-classifier \
    --document-classifier-name {{example-classifier}} \
    --data-access-role-arn {{arn:aws:iam::123456789012:role/service-role/AmazonComprehendServiceRole-example-role}} \
    --input-data-config {{"S3Uri=s3://amzn-s3-demo-bucket/"}} \
    --language-code {{en}}
```
Output:

```
{
    "DocumentClassifierArn": "arn:aws:comprehend:us-west-2:123456789012:document-classifier/example-classifier"
}
```
For more information, see [Custom Classification](https://docs.aws.amazon.com/comprehend/latest/dg/how-document-classification.html) in the *Amazon Comprehend Developer Guide*.
+  For API details, see [CreateDocumentClassifier](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehend/create-document-classifier.html) in *AWS CLI Command Reference*.

## create-endpoint

<a name="comprehend_CreateEndpoint_cli_topic"></a>

The following code example shows how to use create-endpoint.

AWS CLI
To create an endpoint for a custom model
The following create-endpoint example creates an endpoint for synchronous inference for a previously trained custom model.

```
aws comprehend create-endpoint \
    --endpoint-name {{example-classifier-endpoint-1}} \
    --model-arn {{arn:aws:comprehend:us-west-2:123456789012:document-classifier/example-classifier}} \
    --desired-inference-units {{1}}
```
Output:

```
{
    "EndpointArn": "arn:aws:comprehend:us-west-2:123456789012:document-classifier-endpoint/example-classifier-endpoint-1"
}
```
For more information, see [Managing Amazon Comprehend endpoints](https://docs.aws.amazon.com/comprehend/latest/dg/manage-endpoints.html) in the *Amazon Comprehend Developer Guide*.
+  For API details, see [CreateEndpoint](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehend/create-endpoint.html) in *AWS CLI Command Reference*.
