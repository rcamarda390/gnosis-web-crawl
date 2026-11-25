---
title: "CodeBuild examples using AWS CLI: list-build-batches-for-project"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codebuild_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeBuild examples using AWS CLI: list-build-batches-for-project."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codebuild-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codebuild-code-examples-13.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codebuild-code-examples-15.md
---

# CodeBuild examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codebuild_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeBuild examples using AWS CLI: list-build-batches-for-project.

## list-build-batches-for-project

<a name="codebuild_ListBuildBatchesForProject_cli_topic"></a>

The following code example shows how to use list-build-batches-for-project.

AWS CLI
To list batch builds for a specific build project in AWS CodeBuild.
The following list-build-batches-for-project example lists the CodeBuild batch builds for the specified project.

```
aws codebuild list-build-batches-for-project \
    --project-name {{"<project-name>"}}
```
Output:

```
{
    "ids": [
        "<project-name>:<batch-ID>",
        "<project-name>:<batch-ID>"
    ]
}
```
For more information, see [Batch builds in AWS CodeBuild](https://docs.aws.amazon.com/codebuild/latest/userguide/batch-build.html) in the *AWS CodeBuild User Guide*.
+  For API details, see [ListBuildBatchesForProject](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codebuild/list-build-batches-for-project.html) in *AWS CLI Command Reference*.

## list-build-batches

<a name="codebuild_ListBuildBatches_cli_topic"></a>

The following code example shows how to use list-build-batches.

AWS CLI
To list batch builds in AWS CodeBuild.
The following list-build-batches example lists the CodeBuild batch builds for the current account.

```
aws codebuild list-build-batches
```
Output:

```
{
    "ids": [
        "<project-name>:<batch-ID>",
        "<project-name>:<batch-ID>"
    ]
}
```
For more information, see [Run builds in batches](https://docs.aws.amazon.com/codebuild/latest/userguide/batch-build.html) in the *AWS CodeBuild User Guide*.
+  For API details, see [ListBuildBatches](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codebuild/list-build-batches.html) in *AWS CLI Command Reference*.

## list-builds-for-project

<a name="codebuild_ListBuildsForProject_cli_topic"></a>

The following code example shows how to use list-builds-for-project.

AWS CLI
To view a list of builds for an AWS CodeBuild build project.
The following list-builds-for-project example lists the build IDs in descending order for the specified CodeBuild build project.

```
aws codebuild list-builds-for-project \
    --project-name {{codebuild-demo-project}} \
    --sort-order {{DESCENDING}}
```
Output:

```
{
    "ids": [
        "codebuild-demo-project:a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "codebuild-demo-project:a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "codebuild-demo-project:a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
        "codebuild-demo-project:a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
        "codebuild-demo-project:a1b2c3d4-5678-90ab-cdef-EXAMPLE55555"
    ]
}
```
For more information, see [View a list of build IDs for a build project in AWS CodeBuild](https://docs.aws.amazon.com/codebuild/latest/userguide/view-builds-for-project.html) in the *AWS CodeBuild User Guide*.
+  For API details, see [ListBuildsForProject](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codebuild/list-builds-for-project.html) in *AWS CLI Command Reference*.
