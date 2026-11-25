---
title: "Amazon ECR examples using AWS CLI: describe-repositories"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecr_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon ECR examples using AWS CLI: describe-repositories."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-code-examples-7.md
---

# Amazon ECR examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecr_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon ECR examples using AWS CLI: describe-repositories.

## describe-repositories

<a name="ecr_DescribeRepositories_cli_topic"></a>

The following code example shows how to use describe-repositories.

AWS CLI
To describe the repositories in a registry
The following describe-repositories example describes the repositories in the default registry for an account.

```
aws ecr describe-repositories
```
Output:

```
{
    "repositories": [
        {
            "registryId": "123456789012",
            "repositoryName": "ubuntu",
            "repositoryArn": "arn:aws:ecr:us-west-2:123456789012:repository/ubuntu"
        },
        {
            "registryId": "123456789012",
            "repositoryName": "test",
            "repositoryArn": "arn:aws:ecr:us-west-2:123456789012:repository/test"
        }
    ]
}
```
For more information, see [Viewing the contents and details of a private repository in Amazon ECR](https://docs.aws.amazon.com/AmazonECR/latest/userguide/repository-info.html) in the *Amazon ECR User Guide*.
+  For API details, see [DescribeRepositories](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecr/describe-repositories.html) in *AWS CLI Command Reference*.

## get-authorization-token

<a name="ecr_GetAuthorizationToken_cli_topic"></a>

The following code example shows how to use get-authorization-token.

AWS CLI
To get an authorization token for your default registry
The following get-authorization-token example command gets an authorization token for your default registry.

```
aws ecr get-authorization-token
```
Output:

```
{
    "authorizationData": [
        {
            "authorizationToken": "QVdTOkN...",
            "expiresAt": 1448875853.241,
            "proxyEndpoint": "https://123456789012.dkr.ecr.us-west-2.amazonaws.com"
        }
    ]
}
```
For more information, see [Private registry authentication in Amazon ECR](https://docs.aws.amazon.com/AmazonECR/latest/userguide/registry_auth.html) in the *Amazon ECR User Guide*.
+  For API details, see [GetAuthorizationToken](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecr/get-authorization-token.html) in *AWS CLI Command Reference*.

## get-download-url-for-layer

<a name="ecr_GetDownloadUrlForLayer_cli_topic"></a>

The following code example shows how to use get-download-url-for-layer.

AWS CLI
To get the download URL of a layer
The following get-download-url-for-layer example displays the download URL of a layer with the digest sha256:6171c7451a50945f8ddd72f7732cc04d7a0d1f48138a426b2e64387fdeb834ed in the cluster-autoscaler repository.

```
aws ecr get-download-url-for-layer \
    --repository-name {{cluster-autoscaler}}  \
    --layer-digest {{sha256:6171c7451a50945f8ddd72f7732cc04d7a0d1f48138a426b2e64387fdeb834ed}}
```
Output:

```
{
    "downloadUrl": "https://prod-us-west-2-starport-layer-bucket.s3.us-west-2.amazonaws.com/e501-123456789012-a1b2c3d4-5678-90ab-cdef-EXAMPLE22222/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Date=20190814T220617Z&X-Amz-SignedHeaders=host&X-Amz-Expires=3600&X-Amz-Credential=AKIA32P3D2JDNMVAJLGF%2F20190814%2Fus-west-2%2Fs3%2Faws4_request&X-Amz-Signature=9161345894947a1672467a0da7a1550f2f7157318312fe4941b59976239c3337",
    "layerDigest": "sha256:6171c7451a50945f8ddd72f7732cc04d7a0d1f48138a426b2e64387fdeb834ed"
}
```
For more information, see [Pulling an image to your local environment from an Amazon ECR private repository](https://docs.aws.amazon.com/AmazonECR/latest/userguide/docker-pull-ecr-image.html) in the *Amazon ECR User Guide*.
+  For API details, see [GetDownloadUrlForLayer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecr/get-download-url-for-layer.html) in *AWS CLI Command Reference*.
