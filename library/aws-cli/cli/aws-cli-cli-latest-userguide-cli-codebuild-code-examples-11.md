---
title: "CodeBuild examples using AWS CLI: delete-build-batch"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codebuild_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeBuild examples using AWS CLI: delete-build-batch."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codebuild-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codebuild-code-examples-10.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codebuild-code-examples-12.md
---

# CodeBuild examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codebuild_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeBuild examples using AWS CLI: delete-build-batch.

## delete-build-batch

<a name="codebuild_DeleteBuildBatch_cli_topic"></a>

The following code example shows how to use delete-build-batch.

AWS CLI
To delete a batch build in AWS CodeBuild.
The following delete-build-batch example deletes the specified batch build.

```
aws codebuild delete-build-batch \
    --id {{<project-name>:<batch-ID>}}
```
Output:

```
{
    "statusCode": "BATCH_DELETED",
    "buildsDeleted": [
        "arn:aws:codebuild:<region-ID>:<account-ID>:build/<project-name>:<build-ID>",
        "arn:aws:codebuild:<region-ID>:<account-ID>:build/<project-name>:<build-ID>",
        "arn:aws:codebuild:<region-ID>:<account-ID>:build/<project-name>:<build-ID>",
        "arn:aws:codebuild:<region-ID>:<account-ID>:build/<project-name>:<build-ID>"
    ],
    "buildsNotDeleted": []
}
```
For more information, see [Batch builds in AWS CodeBuild](https://docs.aws.amazon.com/codebuild/latest/userguide/batch-build.html) in the *AWS CodeBuild User Guide*.
+  For API details, see [DeleteBuildBatch](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codebuild/delete-build-batch.html) in *AWS CLI Command Reference*.

## delete-project

<a name="codebuild_DeleteProject_cli_topic"></a>

The following code example shows how to use delete-project.

AWS CLI
To delete an AWS CodeBuild build project
The following delete-project example deletes the specified CodeBuild build project.

```
aws codebuild delete-project \
    --name {{my-project}}
```
This command produces no output.
For more information, see [Delete build projects in AWS CodeBuild](https://docs.aws.amazon.com/codebuild/latest/userguide/delete-project.html) in the *AWS CodeBuild User Guide*.
+  For API details, see [DeleteProject](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codebuild/delete-project.html) in *AWS CLI Command Reference*.

## delete-report-group

<a name="codebuild_DeleteReportGroup_cli_topic"></a>

The following code example shows how to use delete-report-group.

AWS CLI
To delete a report groups in AWS CodeBuild.
The following delete-report-group example deletes the report group with the specified ARN.

```
aws codebuild delete-report-group \
    --arn {{arn:aws:codebuild:<region-ID>:<user-ID>:report-group/<report-group-name>}}
```
This command produces no output.
For more information, see [Working with report groups](https://docs.aws.amazon.com/codebuild/latest/userguide/test-report-group.html) in the *AWS CodeBuild User Guide*.
+  For API details, see [DeleteReportGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codebuild/delete-report-group.html) in *AWS CLI Command Reference*.

## delete-report

<a name="codebuild_DeleteReport_cli_topic"></a>

The following code example shows how to use delete-report.

AWS CLI
To delete a report in AWS CodeBuild.
The following delete-report example deletes the specified report.

```
aws codebuild delete-report \
    --arn {{arn:aws:codebuild:<region-ID>:<account-ID>:report/<report-group-name>:<report-ID>}}
```
This command produces no output.
For more information, see [Working with reports](https://docs.aws.amazon.com/codebuild/latest/userguide/test-report.html) in the *AWS CodeBuild User Guide*.
+  For API details, see [DeleteReport](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codebuild/delete-report.html) in *AWS CLI Command Reference*.
