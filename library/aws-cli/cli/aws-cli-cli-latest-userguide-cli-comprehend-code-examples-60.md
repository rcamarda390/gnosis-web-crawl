---
title: "Amazon Comprehend examples using AWS CLI: update-endpoint"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_comprehend_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Comprehend examples using AWS CLI: update-endpoint."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehend-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehend-code-examples-59.md
---

# Amazon Comprehend examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_comprehend_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Comprehend examples using AWS CLI: update-endpoint.

## update-endpoint

<a name="comprehend_UpdateEndpoint_cli_topic"></a>

The following code example shows how to use update-endpoint.

AWS CLI
Example 1: To update an endpoint's inference units
The following update-endpoint example updates information about an endpoint. In this example, the number of inference units is increased.

```
aws comprehend update-endpoint \
    --endpoint-arn {{arn:aws:comprehend:us-west-2:123456789012:document-classifier-endpoint/example-classifier-endpoint}} \
    --desired-inference-units {{2}}
```
This command produces no output.
For more information, see [Managing Amazon Comprehend endpoints](https://docs.aws.amazon.com/comprehend/latest/dg/manage-endpoints.html) in the *Amazon Comprehend Developer Guide*.
Example 2: To update an endpoint's actie model
The following update-endpoint example updates information about an endpoint. In this example, the active model is changed.

```
aws comprehend update-endpoint \
    --endpoint-arn {{arn:aws:comprehend:us-west-2:123456789012:document-classifier-endpoint/example-classifier-endpoint}} \
    --desired-model-arn {{arn:aws:comprehend:us-west-2:123456789012:document-classifier/example-classifier-new}}
```
This command produces no output.
For more information, see [Managing Amazon Comprehend endpoints](https://docs.aws.amazon.com/comprehend/latest/dg/manage-endpoints.html) in the *Amazon Comprehend Developer Guide*.
+  For API details, see [UpdateEndpoint](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehend/update-endpoint.html) in *AWS CLI Command Reference*.

## update-flywheel

<a name="comprehend_UpdateFlywheel_cli_topic"></a>

The following code example shows how to use update-flywheel.

AWS CLI
To update a flywheel configuration
The following update-flywheel example updates a flywheel configuration. In this example, the active model for the flywheel is updated.

```
aws comprehend update-flywheel \
    --flywheel-arn {{arn:aws:comprehend:us-west-2:123456789012:flywheel/example-flywheel-1}} \
    --active-model-arn {{arn:aws:comprehend:us-west-2:123456789012:document-classifier/example-classifier/version/new-example-classifier-model}}
```
Output:

```
{
    "FlywheelProperties": {
        "FlywheelArn": "arn:aws:comprehend:us-west-2:123456789012:flywheel/flywheel-entity",
        "ActiveModelArn": "arn:aws:comprehend:us-west-2:123456789012:document-classifier/example-classifier/version/new-example-classifier-model",
        "DataAccessRoleArn": "arn:aws:iam::123456789012:role/service-role/AmazonComprehendServiceRole-example-role",
        "TaskConfig": {
            "LanguageCode": "en",
            "DocumentClassificationConfig": {
                "Mode": "MULTI_CLASS"
            }
        },
        "DataLakeS3Uri": "s3://amzn-s3-demo-bucket/flywheel-entity/schemaVersion=1/20230616T200543Z/",
        "DataSecurityConfig": {},
        "Status": "ACTIVE",
        "ModelType": "DOCUMENT_CLASSIFIER",
        "CreationTime": "2023-06-16T20:05:43.242000+00:00",
        "LastModifiedTime": "2023-06-19T04:00:43.027000+00:00",
        "LatestFlywheelIteration": "20230619T040032Z"
    }
}
```
For more information, see [Flywheel overview](https://docs.aws.amazon.com/comprehend/latest/dg/flywheels-about.html) in the *Amazon Comprehend Developer Guide*.
+  For API details, see [UpdateFlywheel](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehend/update-flywheel.html) in *AWS CLI Command Reference*.
