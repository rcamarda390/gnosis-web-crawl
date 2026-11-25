---
title: "Amazon ECR examples using AWS CLI: delete-repository-policy"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecr_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon ECR examples using AWS CLI: delete-repository-policy."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-code-examples-5.md
---

# Amazon ECR examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecr_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon ECR examples using AWS CLI: delete-repository-policy.

## delete-repository-policy

<a name="ecr_DeleteRepositoryPolicy_cli_topic"></a>

The following code example shows how to use delete-repository-policy.

AWS CLI
To delete the repository policy for a repository
The following delete-repository-policy example deletes the repository policy for the cluster-autoscaler repository.

```
aws ecr delete-repository-policy \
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
+  For API details, see [DeleteRepositoryPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecr/delete-repository-policy.html) in *AWS CLI Command Reference*.

## delete-repository

<a name="ecr_DeleteRepository_cli_topic"></a>

The following code example shows how to use delete-repository.

AWS CLI
To delete a repository
The following delete-repository example command force deletes the specified repository in the default registry for an account. The --force flag is required if the repository contains images.

```
aws ecr delete-repository \
    --repository-name {{ubuntu}} \
    --force
```
Output:

```
{
    "repository": {
        "registryId": "123456789012",
        "repositoryName": "ubuntu",
        "repositoryArn": "arn:aws:ecr:us-west-2:123456789012:repository/ubuntu"
    }
}
```
For more information, see [Deleting a Repository](https://docs.aws.amazon.com/AmazonECR/latest/userguide/repository-delete.html) in the *Amazon ECR User Guide*.
+  For API details, see [DeleteRepository](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecr/delete-repository.html) in *AWS CLI Command Reference*.

## describe-image-scan-findings

<a name="ecr_DescribeImageScanFindings_cli_topic"></a>

The following code example shows how to use describe-image-scan-findings.

AWS CLI
To describe the scan findings for an image
The following describe-image-scan-findings example returns the image scan findings for an image using the image digest in the specified repository in the default registry for an account.

```
aws ecr describe-image-scan-findings \
    --repository-name {{sample-repo}} \
    --image-id {{imageDigest=sha256:74b2c688c700ec95a93e478cdb959737c148df3fbf5ea706abe0318726e885e6}}
```
Output:
