---
title: "Amazon ECR examples using AWS CLI: create-repository"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecr_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon ECR examples using AWS CLI: create-repository."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-code-examples-4.md
---

# Amazon ECR examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecr_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon ECR examples using AWS CLI: create-repository.

## create-repository

<a name="ecr_CreateRepository_cli_topic"></a>

The following code example shows how to use create-repository.

AWS CLI
Example 1: To create a repository
The following create-repository example creates a repository inside the specified namespace in the default registry for an account.

```
aws ecr create-repository \
    --repository-name {{project-a/sample-repo}}
```
Output:

```
{
    "repository": {
        "registryId": "123456789012",
        "repositoryName": "project-a/sample-repo",
        "repositoryArn": "arn:aws:ecr:us-west-2:123456789012:repository/project-a/sample-repo"
    }
}
```
For more information, see [Creating a Repository](https://docs.aws.amazon.com/AmazonECR/latest/userguide/repository-create.html) in the *Amazon ECR User Guide*.
Example 2: To create a repository configured with image tag immutability
The following create-repository example creates a repository configured for tag immutability in the default registry for an account.

```
aws ecr create-repository \
    --repository-name {{project-a/sample-repo}} \
    --image-tag-mutability {{IMMUTABLE}}
```
Output:

```
{
    "repository": {
        "registryId": "123456789012",
        "repositoryName": "project-a/sample-repo",
        "repositoryArn": "arn:aws:ecr:us-west-2:123456789012:repository/project-a/sample-repo",
        "imageTagMutability": "IMMUTABLE"
    }
}
```
For more information, see [Image Tag Mutability](https://docs.aws.amazon.com/AmazonECR/latest/userguide/image-tag-mutability.html) in the *Amazon ECR User Guide*.
Example 3: To create a repository configured with a scanning configuration
The following create-repository example creates a repository configured to perform a vulnerability scan on image push in the default registry for an account.

```
aws ecr create-repository \
    --repository-name {{project-a/sample-repo}} \
    --image-scanning-configuration {{scanOnPush=true}}
```
Output:

## create-repository (cont. 1)

```
{
    "repository": {
        "registryId": "123456789012",
        "repositoryName": "project-a/sample-repo",
        "repositoryArn": "arn:aws:ecr:us-west-2:123456789012:repository/project-a/sample-repo",
        "imageScanningConfiguration": {
            "scanOnPush": true
        }
    }
}
```
For more information, see [Image Scanning](https://docs.aws.amazon.com/AmazonECR/latest/userguide/image-scanning.html) in the *Amazon ECR User Guide*.
+  For API details, see [CreateRepository](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecr/create-repository.html) in *AWS CLI Command Reference*.

## delete-lifecycle-policy

<a name="ecr_DeleteLifecyclePolicy_cli_topic"></a>

The following code example shows how to use delete-lifecycle-policy.

AWS CLI
To delete the lifecycle policy for a repository
The following delete-lifecycle-policy example deletes the lifecycle policy for the hello-world repository.

```
aws ecr delete-lifecycle-policy \
    --repository-name {{hello-world}}
```
Output:

```
{
    "registryId": "123456789012",
    "repositoryName": "hello-world",
    "lifecyclePolicyText": "{\"rules\":[{\"rulePriority\":1,\"description\":\"Remove untagged images.\",\"selection\":{\"tagStatus\":\"untagged\",\"countType\":\"sinceImagePushed\",\"countUnit\":\"days\",\"countNumber\":10},\"action\":{\"type\":\"expire\"}}]}",
    "lastEvaluatedAt": 0.0
}
```
For more information, see [Automate the cleanup of images by using lifecycle policies in Amazon ECR](https://docs.aws.amazon.com/AmazonECR/latest/userguide/LifecyclePolicies.html) in the *Amazon ECR User Guide*.
+  For API details, see [DeleteLifecyclePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecr/delete-lifecycle-policy.html) in *AWS CLI Command Reference*.
