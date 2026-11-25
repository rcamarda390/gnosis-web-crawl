---
title: "Amazon ECR examples using AWS CLI: get-repository-policy"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecr_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon ECR examples using AWS CLI: get-repository-policy."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-code-examples-9.md
---

# Amazon ECR examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecr_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon ECR examples using AWS CLI: get-repository-policy.

## get-repository-policy

<a name="ecr_GetRepositoryPolicy_cli_topic"></a>

The following code example shows how to use get-repository-policy.

AWS CLI
To retrieve the repository policy for a repository
The following get-repository-policy example displays details about the repository policy for the cluster-autoscaler repository.

```
aws ecr get-repository-policy \
    --repository-name {{cluster-autoscaler}}
```
Output:

```
{
    "registryId": "123456789012",
    "repositoryName": "cluster-autoscaler",
    "policyText": "{\n  \"Version\" : \"2008-10-17\",\n  \"Statement\" : [ {\n    \"Sid\" : \"allow public pull\",\n    \"Effect\" : \"Allow\",\n    \"Principal\" : \"*\",\n    \"Action\" : [ \"ecr:BatchCheckLayerAvailability\", \"ecr:BatchGetImage\", \"ecr:GetDownloadUrlForLayer\" ]\n  } ]\n}"
}
```
For more information, see [Private repository policies in Amazon ECR](https://docs.aws.amazon.com/AmazonECR/latest/userguide/repository-policies.html) in the *Amazon ECR User Guide*.
+  For API details, see [GetRepositoryPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecr/get-repository-policy.html) in *AWS CLI Command Reference*.

## initiate-layer-upload

<a name="ecr_InitiateLayerUpload_cli_topic"></a>

The following code example shows how to use initiate-layer-upload.

AWS CLI
To initiate an image layer upload
The following initiate-layer-upload example initiates an image layer upload to the layer-test repository.

```
aws ecr initiate-layer-upload \
    --repository-name {{layer-test}}
```
Output:

```
{
    "partSize": 10485760,
    "uploadId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Pushing an image to an Amazon ECR private repository](https://docs.aws.amazon.com/AmazonECR/latest/userguide/image-push.html) in the *Amazon ECR User Guide*.
+  For API details, see [InitiateLayerUpload](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecr/initiate-layer-upload.html) in *AWS CLI Command Reference*.

## list-images

<a name="ecr_ListImages_cli_topic"></a>

The following code example shows how to use list-images.

AWS CLI
To list the images in a repository
The following list-images example displays a list of the images in the cluster-autoscaler repository.

```
aws ecr list-images \
    --repository-name {{cluster-autoscaler}}
```
Output:

```
{
    "imageIds": [
        {
            "imageDigest": "sha256:99c6fb4377e9a420a1eb3b410a951c9f464eff3b7dbc76c65e434e39b94b6570",
            "imageTag": "v1.13.8"
        },
        {
            "imageDigest": "sha256:99c6fb4377e9a420a1eb3b410a951c9f464eff3b7dbc76c65e434e39b94b6570",
            "imageTag": "v1.13.7"
        },
        {
            "imageDigest": "sha256:4a1c6567c38904384ebc64e35b7eeddd8451110c299e3368d2210066487d97e5",
            "imageTag": "v1.13.6"
        }
    ]
}
```
For more information, see [Private images in Amazon ECR](https://docs.aws.amazon.com/AmazonECR/latest/userguide/images.html) in the *Amazon ECR User Guide*.
+  For API details, see [ListImages](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecr/list-images.html) in *AWS CLI Command Reference*.

## list-tags-for-resource

<a name="ecr_ListTagsForResource_cli_topic"></a>

The following code example shows how to use list-tags-for-resource.

AWS CLI
To list the tags for repository
The following list-tags-for-resource example displays a list of the tags associated with the hello-world repository.

```
aws ecr list-tags-for-resource \
    --resource-arn {{arn:aws:ecr:us-west-2:123456789012:repository/hello-world}}
```
Output:

```
{
    "tags": [
        {
            "Key": "Stage",
            "Value": "Integ"
        }
    ]
}
```
For more information, see [Tagging a private repository in Amazon ECR](https://docs.aws.amazon.com/AmazonECR/latest/userguide/ecr-using-tags.html) in the *Amazon ECR User Guide*.
+  For API details, see [ListTagsForResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecr/list-tags-for-resource.html) in *AWS CLI Command Reference*.
