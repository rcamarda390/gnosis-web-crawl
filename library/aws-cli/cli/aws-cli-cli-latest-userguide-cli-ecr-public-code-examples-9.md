---
title: "Amazon ECR Public examples using AWS CLI: describe-repositories"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecr-public_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon ECR Public examples using AWS CLI: describe-repositories."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-public-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-public-code-examples-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-public-code-examples-10.md
---

# Amazon ECR Public examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecr-public_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon ECR Public examples using AWS CLI: describe-repositories.

## describe-repositories

<a name="ecr-public_DescribeRepositories_cli_topic"></a>

The following code example shows how to use describe-repositories.

AWS CLI
Example 1: To describe a repository in a public registry
The following describe-repositories example describes a repository named project-a/nginx-web-app in a public registry.

```
aws ecr-public describe-repositories \
    --repository-names {{project-a/nginx-web-app}}
```
Output:

```
{
    "repositories": [
        {
            "repositoryArn": "arn:aws:ecr-public::123456789012:repository/project-a/nginx-web-app",
            "registryId": "123456789012",
            "repositoryName": "project-a/nginx-web-app",
            "repositoryUri": "public.ecr.aws/public-registry-custom-alias/project-a/nginx-web-app",
            "createdAt": "2024-07-07T00:07:56.526000-05:00"
        }
    ]
}
```
For more information, see [Viewing the contents and details of a repository in Amazon ECR public](https://docs.aws.amazon.com/AmazonECR/latest/public/public-repository-info.html) in the *Amazon ECR Public User Guide*.
Example 2: To describe all repositories in a public registry in a table
The following describe-repositories example describes all repositories in a public registry and then outputs the repository names into a table format.

```
aws ecr-public describe-repositories \
    --region {{us-east-1}} \
    --output {{table}} \
    --query {{"repositories[*].repositoryName"}}
```
Output:

## describe-repositories (cont. 1)

```
-----------------------------
|   DescribeRepositories    |
+---------------------------+
|  project-a/nginx-web-app  |
|  nginx                    |
|  myfirstrepo1             |
|  helm-test-chart          |
|  test-ecr-public          |
|  nginx-web-app            |
|  sample-repo              |
+---------------------------+
```
For more information, see [Viewing the contents and details of a repository in Amazon ECR public](https://docs.aws.amazon.com/AmazonECR/latest/public/public-repository-info.html) in the *Amazon ECR Public User Guide*.
+  For API details, see [DescribeRepositories](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecr-public/describe-repositories.html) in *AWS CLI Command Reference*.

## get-authorization-token

<a name="ecr-public_GetAuthorizationToken_cli_topic"></a>

The following code example shows how to use get-authorization-token.

AWS CLI
Example 1: To retrieve an authorization token for any Amazon ECR public registry that the IAM principal has access
The following get-authorization-token example gets an authorization token with the AWS CLI and sets it to an environment variable.

```
aws ecr-public get-authorization-token \
    --region {{us-east-1}}
```
Output:
