---
title: "Amazon ECR Public examples using AWS CLI: set-repository-policy (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecr-public_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon ECR Public examples using AWS CLI: set-repository-policy (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-public-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-public-code-examples-16.md
---

# Amazon ECR Public examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecr-public_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon ECR Public examples using AWS CLI: set-repository-policy (cont. 2).

## set-repository-policy (cont. 2)

```
aws ecr-public set-repository-policy \
    --repository-name {{project-a/nginx-web-app}} \
    --policy-text {{file://my-repository-policy.json}}
```
Contents of my-repository-policy.json:

```
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AllowCrossAccountPush",
            "Effect": "Allow",
            "Principal": {
                "AWS": "arn:aws:iam::other-or-same-account-id:role/RoleName"
            },
            "Action": [
                "ecr-public:BatchCheckLayerAvailability",
                "ecr-public:PutImage",
                "ecr-public:InitiateLayerUpload",
                "ecr-public:UploadLayerPart",
                "ecr-public:CompleteLayerUpload"
            ]
        }
    ]
}
```
Output:

```
{
    "registryId": "12345678901",
    "repositoryName": "project-a/nginx-web-app",
    "policyText": "{\n  \"Version\" : \"2008-10-17\",\n  \"Statement\" : [ {\n    \"Sid\" : \"AllowCrossAccountPush\",\n    \"Effect\" : \"Allow\",\n    \"Principal\" : {\n      \"AWS\" : \"arn:aws:iam::12345678901:role/RoleName\"\n    },\n    \"Action\" : [ \"ecr-public:BatchCheckLayerAvailability\", \"ecr-public:PutImage\", \"ecr-public:InitiateLayerUpload\", \"ecr-public:UploadLayerPart\", \"ecr-public:CompleteLayerUpload\" ]\n  } ]\n}"
}
```
For more information, see [Public repository policy examples](https://docs.aws.amazon.com/AmazonECR/latest/public/public-repository-policy-examples.html) in the *Amazon ECR Public User Guide*.
+  For API details, see [SetRepositoryPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecr-public/set-repository-policy.html) in *AWS CLI Command Reference*.

## tag-resource

<a name="ecr-public_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
Example 1: To tags an existing public repository in a public registry
The following tag-resource example tags a repository named project-a/nginx-web-app in a public registry.

```
aws ecr-public tag-resource \
    --resource-arn {{arn:aws:ecr-public::123456789012:repository/project-a/nginx-web-app}} \
    --tags {{Key=stack,Value=dev}} \
    --region {{us-west-2}}
```
This command produces no output.
For more information, see [Tag an Amazon ECR Public repository](https://docs.aws.amazon.com/AmazonECR/latest/public/ecr-public-using-tags.html) in the *Amazon ECR Public User Guide*.
Example 2: To tag an existing public repository with multiple tags in a public registry.
The following tag-resource example tags an existing repository with multiple tags.

```
aws ecr-public tag-resource \
    --resource-arn {{arn:aws:ecr-public::123456789012:repository/project-a/nginx-web-app}}  \
    --tags {{Key=key1,Value=value1}} {{Key=key2,Value=value2}} {{Key=key3,Value=value3}} \
    --region {{us-west-2}}
```
This command produces no output.
For more information, see [Tag an Amazon ECR Public repository](https://docs.aws.amazon.com/AmazonECR/latest/public/ecr-public-using-tags.html) in the *Amazon ECR Public User Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecr-public/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="ecr-public_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
Example 1: To untags an existing public repository in a public registry
The following untag-resource example tags a repository named project-a/nginx-web-app in a public registry.

```
aws ecr-public untag-resource \
    --resource-arn {{arn:aws:ecr-public::123456789012:repository/project-a/nginx-web-app}} \
    --tag-keys {{stack}} \
    --region {{us-west-2}}
```
This command produces no output.
For more information, see [Tag an Amazon ECR Public repository](https://docs.aws.amazon.com/AmazonECR/latest/public/ecr-public-using-tags.html) in the *Amazon ECR Public User Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecr-public/untag-resource.html) in *AWS CLI Command Reference*.
