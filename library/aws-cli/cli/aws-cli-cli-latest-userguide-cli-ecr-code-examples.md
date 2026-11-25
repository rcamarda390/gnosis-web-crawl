---
title: "Amazon ECR examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecr_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon ECR examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-code-examples-2.md
---

# Amazon ECR examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecr_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon ECR examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Amazon ECR.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## batch-check-layer-availability

<a name="ecr_BatchCheckLayerAvailability_cli_topic"></a>

The following code example shows how to use batch-check-layer-availability.

AWS CLI
To check the availability of a layer
The following batch-check-layer-availability example checks the availability of a layer with the digest sha256:6171c7451a50945f8ddd72f7732cc04d7a0d1f48138a426b2e64387fdeb834ed in the cluster-autoscaler repository.

```
aws ecr batch-check-layer-availability \
    --repository-name {{cluster-autoscaler}} \
    --layer-digests {{sha256:6171c7451a50945f8ddd72f7732cc04d7a0d1f48138a426b2e64387fdeb834ed}}
```
Output:

```
{
    "layers": [
        {
            "layerDigest": "sha256:6171c7451a50945f8ddd72f7732cc04d7a0d1f48138a426b2e64387fdeb834ed",
            "layerAvailability": "AVAILABLE",
            "layerSize": 2777,
            "mediaType": "application/vnd.docker.container.image.v1+json"
        }
    ],
    "failures": []
}
```
For more information, see [Pushing an image to an Amazon ECR private repository](https://docs.aws.amazon.com/AmazonECR/latest/userguide/image-push.html) in the *Amazon ECR User Guide*.
+  For API details, see [BatchCheckLayerAvailability](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecr/batch-check-layer-availability.html) in *AWS CLI Command Reference*.

## batch-delete-image

<a name="ecr_BatchDeleteImage_cli_topic"></a>

The following code example shows how to use batch-delete-image.

AWS CLI
Example 1: To delete an image
The following batch-delete-image example deletes an image with the tag precise in the specified repository in the default registry for an account.

```
aws ecr batch-delete-image \
    --repository-name {{ubuntu}} \
    --image-ids {{imageTag=precise}}
```
Output:

```
{
    "failures": [],
    "imageIds": [
        {
            "imageTag": "precise",
            "imageDigest": "sha256:19665f1e6d1e504117a1743c0a3d3753086354a38375961f2e665416ef4b1b2f"
        }
    ]
}
```
Example 2: To delete multiple images
The following batch-delete-image example deletes all images tagged with prod and team1 in the specified repository.

```
aws ecr batch-delete-image \
    --repository-name {{MyRepository}} \
    --image-ids {{imageTag=prod}} {{imageTag=team1}}
```
Output:

```
{
    "imageIds": [
        {
            "imageDigest": "sha256:123456789012",
            "imageTag": "prod"
        },
        {
            "imageDigest": "sha256:123456789111",
            "imageTag": "team1"
        }
    ],
    "failures": []
}
```
For more information, see [Deleting an Image](https://docs.aws.amazon.com/AmazonECR/latest/userguide/delete_image.html) in the *Amazon ECR User Guide*.
+  For API details, see [BatchDeleteImage](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecr/batch-delete-image.html) in *AWS CLI Command Reference*.

## batch-get-image

<a name="ecr_BatchGetImage_cli_topic"></a>

The following code example shows how to use batch-get-image.

AWS CLI
Example 1: To get an image
The following batch-get-image example gets an image with the tag v1.13.6 in a repository called cluster-autoscaler in the default registry for an account.

```
aws ecr batch-get-image \
    --repository-name {{cluster-autoscaler}} \
    --image-ids {{imageTag=v1.13.6}}
```
Output:
