---
title: "Amazon ECR examples using AWS CLI: put-image-scanning-configuration"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecr_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon ECR examples using AWS CLI: put-image-scanning-configuration."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-code-examples-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-code-examples-10.md
---

# Amazon ECR examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecr_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon ECR examples using AWS CLI: put-image-scanning-configuration.

## put-image-scanning-configuration

<a name="ecr_PutImageScanningConfiguration_cli_topic"></a>

The following code example shows how to use put-image-scanning-configuration.

AWS CLI
To update the image scanning configuration for a repository
The following put-image-scanning-configuration example updates the image scanning configuration for the specified repository.

```
aws ecr put-image-scanning-configuration \
    --repository-name {{sample-repo}} \
    --image-scanning-configuration {{scanOnPush=true}}
```
Output:

```
{
    "registryId": "123456789012",
    "repositoryName": "sample-repo",
    "imageScanningConfiguration": {
        "scanOnPush": true
    }
}
```
For more information, see [Image Scanning](https://docs.aws.amazon.com/AmazonECR/latest/userguide/image-scanning.html) in the *Amazon ECR User Guide*.
+  For API details, see [PutImageScanningConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecr/put-image-scanning-configuration.html) in *AWS CLI Command Reference*.

## put-image-tag-mutability

<a name="ecr_PutImageTagMutability_cli_topic"></a>

The following code example shows how to use put-image-tag-mutability.

AWS CLI
To update the image tag mutability setting for a repository
The following put-image-tag-mutability example configures the specified repository for tag immutability. This prevents all image tags within the repository from being overwritten.

```
aws ecr put-image-tag-mutability \
    --repository-name {{hello-repository}} \
    --image-tag-mutability {{IMMUTABLE}}
```
Output:

```
{
    "registryId": "123456789012",
    "repositoryName": "sample-repo",
    "imageTagMutability": "IMMUTABLE"
}
```
For more information, see [Image Tag Mutability](https://docs.aws.amazon.com/AmazonECR/latest/userguide/image-tag-mutability.html) in the *Amazon ECR User Guide*.
+  For API details, see [PutImageTagMutability](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecr/put-image-tag-mutability.html) in *AWS CLI Command Reference*.

## put-image

<a name="ecr_PutImage_cli_topic"></a>

The following code example shows how to use put-image.

AWS CLI
To retag an image with its manifest
The following put-image example creates a new tag in the hello-world repository with an existing image manifest.

```
aws ecr put-image \
    --repository-name {{hello-world}} \
    --image-tag {{2019.08}} \
    --image-manifest {{file://hello-world.manifest.json}}
```
Contents of hello-world.manifest.json:
