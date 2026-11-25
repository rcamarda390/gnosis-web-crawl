---
title: "IAM examples using AWS CLI: generate-service-last-accessed-details"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use IAM examples using AWS CLI: generate-service-last-accessed-details."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-20.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-22.md
---

# IAM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use IAM examples using AWS CLI: generate-service-last-accessed-details.

## generate-service-last-accessed-details

<a name="iam_GenerateServiceLastAccessedDetails_cli_topic"></a>

The following code example shows how to use generate-service-last-accessed-details.

AWS CLI
Example 1: To generate a service access report for a custom policy
The following generate-service-last-accessed-details example starts a background job to generate a report that lists the services accessed by IAM users and other entities with a custom policy named intern-boundary. You can display the report after it is created by running the get-service-last-accessed-details command.

```
aws iam generate-service-last-accessed-details \
    --arn {{arn:aws:iam::123456789012:policy/intern-boundary}}
```
Output:

```
{
    "JobId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
Example 2: To generate a service access report for the AWS managed AdministratorAccess policy
The following generate-service-last-accessed-details example starts a background job to generate a report that lists the services accessed by IAM users and other entities with the AWS managed AdministratorAccess policy. You can display the report after it is created by running the get-service-last-accessed-details command.

```
aws iam generate-service-last-accessed-details \
    --arn {{arn:aws:iam::aws:policy/AdministratorAccess}}
```
Output:

```
{
    "JobId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
}
```
For more information, see [Refining permissions in AWS using last accessed information](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_access-advisor.html) in the *AWS IAM User Guide*.
+  For API details, see [GenerateServiceLastAccessedDetails](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/generate-service-last-accessed-details.html) in *AWS CLI Command Reference*.

## get-access-key-last-used

<a name="iam_GetAccessKeyLastUsed_cli_topic"></a>

The following code example shows how to use get-access-key-last-used.

AWS CLI
To retrieve information about when the specified access key was last used
The following get-access-key-last-used example retrieves information about when the access key AKIAIOSFODNN7EXAMPLE was last used.

```
aws iam get-access-key-last-used \
    --access-key-id {{AKIAIOSFODNN7EXAMPLE}}
```
Output:

```
{
    "UserName":  "Bob",
    "AccessKeyLastUsed": {
        "Region": "us-west-2",
        "ServiceName": "iam",
        "LastUsedDate": "2015-06-16T22:45:00Z"
    }
}
```
For more information, see [Managing access keys for IAM users](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_access-keys.html) in the *AWS IAM User Guide*.
+  For API details, see [GetAccessKeyLastUsed](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/get-access-key-last-used.html) in *AWS CLI Command Reference*.

## get-account-authorization-details

<a name="iam_GetAccountAuthorizationDetails_cli_topic"></a>

The following code example shows how to use get-account-authorization-details.

AWS CLI
To list an AWS account's IAM users, groups, roles, and policies
The following get-account-authorization-details example returns information about all IAM users, groups, roles, and policies in the AWS account.

```
aws iam get-account-authorization-details
```
Output:
