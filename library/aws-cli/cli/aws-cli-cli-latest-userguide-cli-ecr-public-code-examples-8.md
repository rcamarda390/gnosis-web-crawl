---
title: "Amazon ECR Public examples using AWS CLI: describe-images (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecr-public_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon ECR Public examples using AWS CLI: describe-images (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-public-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-public-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-public-code-examples-9.md
---

# Amazon ECR Public examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecr-public_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon ECR Public examples using AWS CLI: describe-images (cont. 2).

## describe-images (cont. 2)

Example 2: To describe images from the repository by sort imageTags & imagePushedAt
The following describe-images example describe images within repository named project-a/nginx-web-app in a public registry.

```
aws ecr-public describe-images \
    --repository-name {{project-a/nginx-web-app}} \
    --query '{{sort_by(imageDetails,& imagePushedAt)[*].imageTags[*]}}' \
    --output {{text}}
```
Output:

```
temp3.0 latest
temp1.0
temp2.0
```
For more information, see [Amazon ECR Public images](https://docs.aws.amazon.com/AmazonECR/latest/public/public-images.html) in the *Amazon ECR Public User Guide*.
Example 3: To describe images from the repository to generate the last 2 image tags pushed in the repository
The following describe-images example gets imagetags details from the repository named project-a/nginx-web-app in a public registry and queries the result to display only the first two records.

```
aws ecr-public describe-images \
    --repository-name {{project-a/nginx-web-app}}  \
    --query '{{sort_by(imageDetails,& imagePushedAt)[*].imageTags[*] | [0:2]}}' \
    --output {{text}}
```
Output:

```
temp3.0 latest
temp1.0
```
For more information, see [Amazon ECR Public images](https://docs.aws.amazon.com/AmazonECR/latest/public/public-images.html) in the *Amazon ECR Public User Guide*.
+  For API details, see [DescribeImages](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecr-public/describe-images.html) in *AWS CLI Command Reference*.

## describe-registries

<a name="ecr-public_DescribeRegistries_cli_topic"></a>

The following code example shows how to use describe-registries.

AWS CLI
To describe all registries in a public registry
The following describe-registries example describes all registries in your account.

```
aws ecr-public describe-registries
```
Output:

```
{
    "registries": [
        {
            "registryId": "123456789012",
            "registryArn": "arn:aws:ecr-public::123456789012:registry/123456789012",
            "registryUri": "public.ecr.aws/publicregistrycustomalias",
            "verified": false,
            "aliases": [
                {
                    "name": "publicregistrycustomalias",
                    "status": "ACTIVE",
                    "primaryRegistryAlias": true,
                    "defaultRegistryAlias": true
                }
            ]
        }
    ]
}
```
For more information, see [Amazon ECR public registries](https://docs.aws.amazon.com/AmazonECR/latest/public/public-registries.html) in the *Amazon ECR Public User Guide*.
+  For API details, see [DescribeRegistries](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecr-public/describe-registries.html) in *AWS CLI Command Reference*.
