---
title: "Amazon ECR Public examples using AWS CLI: put-registry-catalog-data"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecr-public_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon ECR Public examples using AWS CLI: put-registry-catalog-data."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-public-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-public-code-examples-14.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-public-code-examples-16.md
---

# Amazon ECR Public examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecr-public_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon ECR Public examples using AWS CLI: put-registry-catalog-data.

## put-registry-catalog-data

<a name="ecr-public_PutRegistryCatalogData_cli_topic"></a>

The following code example shows how to use put-registry-catalog-data.

AWS CLI
To create or update catalog metadata for a public ECR registry
The following put-registry-catalog-data example creates or updates catalog metadata for an ECR public registry. Only accounts that have the verified account badge can have a registry display name.

```
aws ecr-public put-registry-catalog-data \
    --region {{us-east-1}} \
    --display-name {{<YourCustomPublicRepositoryalias>}}
```
Output:

```
{
    "registryCatalogData": {
        "displayName": "YourCustomPublicRepositoryalias"
    }
}
```
For more information, see [Updating registry settings in Amazon ECR public](https://docs.aws.amazon.com/AmazonECR/latest/public/public-registry-settings.html) in the *Amazon ECR Public User Guide*.
+  For API details, see [PutRegistryCatalogData](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecr-public/put-registry-catalog-data.html) in *AWS CLI Command Reference*.

## put-repository-catalog-data

<a name="ecr-public_PutRepositoryCatalogData_cli_topic"></a>

The following code example shows how to use put-repository-catalog-data.

AWS CLI
To create or update the catalog data for a repository in a public registry
The following put-repository-catalog-data example creates or update catalog data for reposiotry named project-a/nginx-web-app in a public registry, along with logoImageBlob, aboutText, usageText and tags information.

```
aws ecr-public put-repository-catalog-data \
    --repository-name {{project-a/nginx-web-app}} \
    --cli-input-json {{file://repository-catalog-data.json}} \
    --region {{us-east-1}}
```
Contents of repository-catalog-data.json:

```
{
    "repositoryName": "project-a/nginx-web-app",
    "catalogData": {
        "description": "My project-a ECR Public Repository",
        "architectures": [
            "ARM",
            "ARM 64",
            "x86",
            "x86-64"
        ],
        "operatingSystems": [
            "Linux"
        ],
        "logoImageBlob": "iVBORw0KGgoA<<truncated-for-better-reading>>ErkJggg==",
        "aboutText": "## Quick reference.",
        "usageText": "## Supported architectures are as follows."
    }
}
```
Output:

## put-repository-catalog-data (cont. 1)

```
{
    "catalogData": {
        "description": "My project-a ECR Public Repository",
        "architectures": [
            "ARM",
            "ARM 64",
            "x86",
            "x86-64"
        ],
        "operatingSystems": [
            "Linux"
        ],
        "logoUrl": "https://d3g9o9u8re44ak.cloudfront.net/logo/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222.png",
        "aboutText": "## Quick reference.",
        "usageText": "## Supported architectures are as follows."
    }
}
```
For more information, see [Specifying the repository catalog data in Amazon ECR public](https://docs.aws.amazon.com/AmazonECR/latest/public/public-repository-catalog-data.html) in the *Amazon ECR Public User Guide*.
+  For API details, see [PutRepositoryCatalogData](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecr-public/put-repository-catalog-data.html) in *AWS CLI Command Reference*.
