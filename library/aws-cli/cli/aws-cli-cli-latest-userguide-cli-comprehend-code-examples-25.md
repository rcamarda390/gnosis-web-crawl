---
title: "Amazon Comprehend examples using AWS CLI: import-model"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_comprehend_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Comprehend examples using AWS CLI: import-model."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehend-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehend-code-examples-24.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehend-code-examples-26.md
---

# Amazon Comprehend examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_comprehend_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Comprehend examples using AWS CLI: import-model.

## import-model

<a name="comprehend_ImportModel_cli_topic"></a>

The following code example shows how to use import-model.

AWS CLI
To import a model
The following import-model example imports a model from a different AWS account. The document classifier model in account 123456789222 has a resource-based policy allowing account 123456789111 to import the model.

```
aws comprehend import-model \
    --source-model-arn {{arn:aws:comprehend:us-west-2:123456789222:document-classifier/example-classifier}}
```
Output:

```
{
    "ModelArn": "arn:aws:comprehend:us-west-2:123456789111:document-classifier/example-classifier"
}
```
For more information, see [Copying custom models between AWS accounts](https://docs.aws.amazon.com/comprehend/latest/dg/custom-copy.html) in the *Amazon Comprehend Developer Guide*.
+  For API details, see [ImportModel](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehend/import-model.html) in *AWS CLI Command Reference*.

## list-datasets

<a name="comprehend_ListDatasets_cli_topic"></a>

The following code example shows how to use list-datasets.

AWS CLI
To list all flywheel datasets
The following list-datasets example lists all datasets associated with a flywheel.

```
aws comprehend list-datasets \
    --flywheel-arn {{arn:aws:comprehend:us-west-2:123456789012:flywheel/flywheel-entity}}
```
Output:

```
{
    "DatasetPropertiesList": [
        {
            "DatasetArn": "arn:aws:comprehend:us-west-2:123456789012:flywheel/flywheel-entity/dataset/example-dataset-1",
            "DatasetName": "example-dataset-1",
            "DatasetType": "TRAIN",
            "DatasetS3Uri": "s3://amzn-s3-demo-bucket/flywheel-entity/schemaVersion=1/20230616T200543Z/datasets/example-dataset-1/20230616T203710Z/",
            "Status": "CREATING",
            "CreationTime": "2023-06-16T20:37:10.400000+00:00"
        },
        {
            "DatasetArn": "arn:aws:comprehend:us-west-2:123456789012:flywheel/flywheel-entity/dataset/example-dataset-2",
            "DatasetName": "example-dataset-2",
            "DatasetType": "TRAIN",
            "DatasetS3Uri": "s3://amzn-s3-demo-bucket/flywheel-entity/schemaVersion=1/20230616T200543Z/datasets/example-dataset-2/20230616T200607Z/",
            "Description": "TRAIN Dataset created by Flywheel creation.",
            "Status": "COMPLETED",
            "NumberOfDocuments": 5572,
            "CreationTime": "2023-06-16T20:06:07.722000+00:00"
        }
    ]
}
```
For more information, see [Flywheel overview](https://docs.aws.amazon.com/comprehend/latest/dg/flywheels-about.html) in the *Amazon Comprehend Developer Guide*.
+  For API details, see [ListDatasets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehend/list-datasets.html) in *AWS CLI Command Reference*.

## list-document-classification-jobs

<a name="comprehend_ListDocumentClassificationJobs_cli_topic"></a>

The following code example shows how to use list-document-classification-jobs.

AWS CLI
To list of all document classification jobs
The following list-document-classification-jobs example lists all document classification jobs.

```
aws comprehend list-document-classification-jobs
```
Output:
