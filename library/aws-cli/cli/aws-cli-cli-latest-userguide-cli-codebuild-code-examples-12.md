---
title: "CodeBuild examples using AWS CLI: delete-source-credentials"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codebuild_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeBuild examples using AWS CLI: delete-source-credentials."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codebuild-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codebuild-code-examples-11.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codebuild-code-examples-13.md
---

# CodeBuild examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codebuild_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeBuild examples using AWS CLI: delete-source-credentials.

## delete-source-credentials

<a name="codebuild_DeleteSourceCredentials_cli_topic"></a>

The following code example shows how to use delete-source-credentials.

AWS CLI
To disconnect from a source provider and remove its access tokens.
The following delete-source-credentials example disconnects from a source provider and removes its tokens. The ARN of source credentials used to connect to the source provider determines which source credentials.

```
aws codebuild delete-source-credentials \
    --arn {{arn-of-your-credentials}}
```
Output:

```
{
    "arn": "arn:aws:codebuild:your-region:your-account-id:token/your-server-type"
}
```
For more information, see [Access your source provider in CodeBuild](https://docs.aws.amazon.com/codebuild/latest/userguide/access-tokens.html) in the *AWS CodeBuild User Guide*.
+  For API details, see [DeleteSourceCredentials](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codebuild/delete-source-credentials.html) in *AWS CLI Command Reference*.

## delete-webhook

<a name="codebuild_DeleteWebhook_cli_topic"></a>

The following code example shows how to use delete-webhook.

AWS CLI
To delete a webhook filter from an AWS CodeBuild project
The following delete-webhook example deletes a webhook from the specified CodeBuild project.

```
aws codebuild delete-webhook \
    --project-name {{my-project}}
```
This command produces no output.
For more information, see [Use webhooks with AWS CodeBuild](https://docs.aws.amazon.com/codebuild/latest/userguide/webhooks.html) in the *AWS CodeBuild User Guide*.
+  For API details, see [DeleteWebhook](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codebuild/delete-webhook.html) in *AWS CLI Command Reference*.

## describe-code-coverages

<a name="codebuild_DescribeCodeCoverages_cli_topic"></a>

The following code example shows how to use describe-code-coverages.

AWS CLI
To get detailed information about code coverage test results in AWS CodeBuild.
The following describe-code-coverages example gets information about the code coverage test results in the specified report.

```
aws codebuild describe-code-coverages \
    --report-arn {{arn:aws:codebuild:<region-ID>:<account-ID>:report/<report-group-name>:<report-ID>}}
```
Output:

```
{
    "codeCoverages": [
        {
            "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "reportARN": "arn:aws:codebuild:<region-ID>:123456789012:report/<report-group-name>:<report-ID>",
            "filePath": "<source-file-1-path>",
            "lineCoveragePercentage": 83.33,
            "linesCovered": 5,
            "linesMissed": 1,
            "branchCoveragePercentage": 50.0,
            "branchesCovered": 1,
            "branchesMissed": 1,
            "expired": "2020-11-20T21:22:45+00:00"
        },
        {
            "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "reportARN": "arn:aws:codebuild:<region-ID>:123456789012:report/<report-group-name>:<report-ID>",
            "filePath": "<source-file-2-path>",
            "lineCoveragePercentage": 90.9,
            "linesCovered": 10,
            "linesMissed": 1,
            "branchCoveragePercentage": 50.0,
            "branchesCovered": 1,
            "branchesMissed": 1,
            "expired": "2020-11-20T21:22:45+00:00"
        }
    ]
}
```
For more information, see [Code coverage reports](https://docs.aws.amazon.com/codebuild/latest/userguide/code-coverage-report.html) in the *AWS CodeBuild User Guide*.
+  For API details, see [DescribeCodeCoverages](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codebuild/describe-code-coverages.html) in *AWS CLI Command Reference*.

## describe-test-cases

<a name="codebuild_DescribeTestCases_cli_topic"></a>

The following code example shows how to use describe-test-cases.

AWS CLI
To get detailed information about test cases in AWS CodeBuild.
The following describe-test-cases example gets information about the test cases in the specified report.

```
aws codebuild describe-test-cases \
    --report-arn {{arn:aws:codebuild:<region-ID>:<account-ID>:report/<report-group-name>:<report-ID>}}
```
Output:
