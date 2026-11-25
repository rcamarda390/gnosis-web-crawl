---
title: "Amazon ECR examples using AWS CLI: start-image-scan"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecr_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon ECR examples using AWS CLI: start-image-scan."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-code-examples-12.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-code-examples-14.md
---

# Amazon ECR examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecr_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon ECR examples using AWS CLI: start-image-scan.

## start-image-scan

<a name="ecr_StartImageScan_cli_topic"></a>

The following code example shows how to use start-image-scan.

AWS CLI
To start an image vulnerability scan
The following start-image-scan example starts an image scan for and specified by the image digest in the specified repository.

```
aws ecr start-image-scan \
    --repository-name {{sample-repo}} \
    --image-id {{imageDigest=sha256:74b2c688c700ec95a93e478cdb959737c148df3fbf5ea706abe0318726e885e6}}
```
Output:

```
{
    "registryId": "123456789012",
    "repositoryName": "sample-repo",
    "imageId": {
        "imageDigest": "sha256:74b2c688c700ec95a93e478cdb959737c148df3fbf5ea706abe0318726e885e6"
    },
    "imageScanStatus": {
        "status": "IN_PROGRESS"
    }
}
```
For more information, see [Image Scanning](https://docs.aws.amazon.com/AmazonECR/latest/userguide/image-scanning.html) in the *Amazon ECR User Guide*.
+  For API details, see [StartImageScan](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecr/start-image-scan.html) in *AWS CLI Command Reference*.

## start-lifecycle-policy-preview

<a name="ecr_StartLifecyclePolicyPreview_cli_topic"></a>

The following code example shows how to use start-lifecycle-policy-preview.

AWS CLI
To create a lifecycle policy preview
The following start-lifecycle-policy-preview example creates a lifecycle policy preview defined by a JSON file for the specified repository.

```
aws ecr start-lifecycle-policy-preview \
    --repository-name {{"project-a/amazon-ecs-sample"}} \
    --lifecycle-policy-text {{"file://policy.json"}}
```
Contents of policy.json:

```
{
    "rules": [
        {
            "rulePriority": 1,
            "description": "Expire images older than 14 days",
            "selection": {
                "tagStatus": "untagged",
                "countType": "sinceImagePushed",
                "countUnit": "days",
                "countNumber": 14
            },
            "action": {
                "type": "expire"
            }
        }
    ]
}
```
Output:

```
{
    "registryId": "123456789012",
    "repositoryName": "project-a/amazon-ecs-sample",
    "lifecyclePolicyText": "{\n    \"rules\": [\n        {\n            \"rulePriority\": 1,\n            \"description\": \"Expire images older than 14 days\",\n            \"selection\": {\n                \"tagStatus\": \"untagged\",\n                \"countType\": \"sinceImagePushed\",\n                \"countUnit\": \"days\",\n                \"countNumber\": 14\n            },\n            \"action\": {\n                \"type\": \"expire\"\n            }\n        }\n    ]\n}\n",
    "status": "IN_PROGRESS"
}
```
For more information, see [Creating a lifecycle policy preview in Amazon ECR](https://docs.aws.amazon.com/AmazonECR/latest/userguide/lpp_creation.html) in the *Amazon ECR User Guide*.
+  For API details, see [StartLifecyclePolicyPreview](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecr/start-lifecycle-policy-preview.html) in *AWS CLI Command Reference*.

## tag-resource

<a name="ecr_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To tag a repository
The following tag-resource example sets a tag with key Stage and value Integ on the hello-world repository.

```
aws ecr tag-resource \
    --resource-arn {{arn:aws:ecr:us-west-2:123456789012:repository/hello-world}} \
    --tags {{Key=Stage,Value=Integ}}
```
This command produces no output.
For more information, see [Tagging a private repository in Amazon ECR](https://docs.aws.amazon.com/AmazonECR/latest/userguide/ecr-using-tags.html) in the *Amazon ECR User Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecr/tag-resource.html) in *AWS CLI Command Reference*.
