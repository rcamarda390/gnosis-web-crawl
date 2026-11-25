---
title: "Amazon ECR Public examples using AWS CLI: describe-image-tags"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecr-public_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon ECR Public examples using AWS CLI: describe-image-tags."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-public-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-public-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-public-code-examples-8.md
---

# Amazon ECR Public examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecr-public_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon ECR Public examples using AWS CLI: describe-image-tags.

## describe-image-tags

<a name="ecr-public_DescribeImageTags_cli_topic"></a>

The following code example shows how to use describe-image-tags.

AWS CLI
Example 1: To describe image tag details in public repository
The following describe-image-tags example describe imagetags in the project-a/nginx-web-app sample repository.

```
aws ecr-public describe-image-tags \
    --repository-name {{project-a/nginx-web-app}} \
    --region {{us-east-1}}
```
Output:

```
{
    "imageTagDetails": [
        {
            "imageTag": "latest",
            "createdAt": "2024-07-10T22:29:00-05:00",
            "imageDetail": {
                "imageDigest": "sha256:b1f9deb5fe3711a3278379ebbcaefbc5d70a2263135db86bd27a0dae150546c2",
                "imageSizeInBytes": 121956548,
                "imagePushedAt": "2024-07-10T22:29:00-05:00",
                "imageManifestMediaType": "application/vnd.docker.distribution.manifest.v2+json",
                "artifactMediaType": "application/vnd.docker.container.image.v1+json"
            }
        }
    ]
}
```
For more information, see [Amazon ECR Public images](https://docs.aws.amazon.com/AmazonECR/latest/public/public-images.html) in the *Amazon ECR Public User Guide*.
+  For API details, see [DescribeImageTags](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecr-public/describe-image-tags.html) in *AWS CLI Command Reference*.

## describe-images

<a name="ecr-public_DescribeImages_cli_topic"></a>

The following code example shows how to use describe-images.

AWS CLI
Example 1: To describe images in a public registry repository
The following describe-images example describes imagesDetails in a repository named project-a/nginx-web-app in a public registry.

```
aws ecr-public describe-images \
    --repository-name {{project-a/nginx-web-app}} \
    --region {{us-east-1}}
```
Output:

## describe-images (cont. 1)

```
{
    "imageDetails": [
        {
            "registryId": "123456789012",
            "repositoryName": "project-a/nginx-web-app",
            "imageDigest": "sha256:0d8c93e72e82fa070d49565c00af32abbe8ddfd7f75e39f4306771ae0628c7e8",
            "imageTags": [
                "temp1.0"
            ],
            "imageSizeInBytes": 123184716,
            "imagePushedAt": "2024-07-23T11:32:49-05:00",
            "imageManifestMediaType": "application/vnd.docker.distribution.manifest.v2+json",
            "artifactMediaType": "application/vnd.docker.container.image.v1+json"
        },
        {
            "registryId": "123456789012",
            "repositoryName": "project-a/nginx-web-app",
            "imageDigest": "sha256:b1f9deb5fe3711a3278379ebbcaefbc5d70a2263135db86bd27a0dae150546c2",
            "imageTags": [
                "temp2.0"
            ],
            "imageSizeInBytes": 121956548,
            "imagePushedAt": "2024-07-23T11:39:38-05:00",
            "imageManifestMediaType": "application/vnd.docker.distribution.manifest.v2+json",
            "artifactMediaType": "application/vnd.docker.container.image.v1+json"
        },
        {
            "registryId": "123456789012",
            "repositoryName": "project-a/nginx-web-app",
            "imageDigest": "sha256:f7a86a0760e2f8d7eff07e515fc87bf4bac45c35376c06f9a280f15ecad6d7e0",
            "imageTags": [
                "temp3.0",
                "latest"
            ],
            "imageSizeInBytes": 232108879,
            "imagePushedAt": "2024-07-22T00:54:34-05:00",
            "imageManifestMediaType": "application/vnd.docker.distribution.manifest.v2+json",
            "artifactMediaType": "application/vnd.docker.container.image.v1+json"
        }
    ]
}
```
For more information, see [Amazon ECR Public images](https://docs.aws.amazon.com/AmazonECR/latest/public/public-images.html) in the *Amazon ECR Public User Guide*.
