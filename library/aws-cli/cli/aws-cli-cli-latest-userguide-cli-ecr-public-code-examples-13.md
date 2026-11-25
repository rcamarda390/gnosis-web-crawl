---
title: "Amazon ECR Public examples using AWS CLI: get-login-password"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecr-public_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon ECR Public examples using AWS CLI: get-login-password."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-public-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-public-code-examples-12.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-public-code-examples-14.md
---

# Amazon ECR Public examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecr-public_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon ECR Public examples using AWS CLI: get-login-password.

## get-login-password

<a name="ecr-public_GetLoginPassword_cli_topic"></a>

The following code example shows how to use get-login-password.

AWS CLI
Example 1: To authenticate docker to an Amazon ECR public registry
The following get-login-password example retrieves and displays an authentication token using the GetAuthorizationToken API that you can use to authenticate to an Amazon ECR public registry.

```
aws ecr-public get-login-password \
    --region {{us-east-1}} \
{{|}} {{docker}} {{login}} \
    --username {{AWS}} \
    --password-stdin {{public.ecr.aws}}
```
This command produces no output. The authentication token is piped to Docker.
For more information, see [Registry authentication in Amazon ECR public](https://docs.aws.amazon.com/AmazonECR/latest/public/public-registry-auth.html) in the *Amazon ECR Public User Guide*.
Example 2: To authenticate docker to your own custom AmazonECR public registry
The following get-login-password example retrieves and displays an authentication token using the GetAuthorizationToken API that you can use to authenticate to your own custom Amazon ECR public registry.

```
aws ecr-public get-login-password \
    --region {{us-east-1}} \
{{|}} {{docker}} {{login}} \
    --username {{AWS}} \
    --password-stdin {{public.ecr.aws/<your-public-registry-custom-alias>}}
```
This command produces no output. The authentication token is piped to Docker.
For more information, see [Registry authentication in Amazon ECR public](https://docs.aws.amazon.com/AmazonECR/latest/public/public-registry-auth.html) in the *Amazon ECR Public User Guide*.
+  For API details, see [GetLoginPassword](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecr-public/get-login-password.html) in *AWS CLI Command Reference*.

## get-registry-catalog-data

<a name="ecr-public_GetRegistryCatalogData_cli_topic"></a>

The following code example shows how to use get-registry-catalog-data.

AWS CLI
To retrieve catalog metadata for a public ECR registry
The following get-registry-catalog-data example retrieves catalog metadata for an ECR public registry.

```
aws ecr-public get-registry-catalog-data \
    --region {{us-east-1}}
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
+  For API details, see [GetRegistryCatalogData](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ecr-public/get-registry-catalog-data.html) in *AWS CLI Command Reference*.
