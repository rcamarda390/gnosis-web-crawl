---
title: "CodeBuild examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codebuild_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeBuild examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codebuild-code-examples-2.md
---

# CodeBuild examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codebuild_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeBuild examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with CodeBuild.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## batch-delete-builds

<a name="codebuild_BatchDeleteBuilds_cli_topic"></a>

The following code example shows how to use batch-delete-builds.

AWS CLI
To delete builds in AWS CodeBuild.
The following batch-delete-builds example deletes builds in CodeBuild with the specified IDs.

```
aws codebuild batch-delete-builds \
    --ids {{my-build-project-one:a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} {{my-build-project-two:a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:

```
{
    "buildsNotDeleted": [
        {
            "id": "arn:aws:codebuild:us-west-2:123456789012:build/my-build-project-one:a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "statusCode": "BUILD_IN_PROGRESS"
        }
    ],
    "buildsDeleted": [
        "arn:aws:codebuild:us-west-2:123456789012:build/my-build-project-two:a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
    ]
}
```
For more information, see [Delete builds in AWS CodeBuild](https://docs.aws.amazon.com/codebuild/latest/userguide/delete-builds.html) in the *AWS CodeBuild User Guide*.
+  For API details, see [BatchDeleteBuilds](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codebuild/batch-delete-builds.html) in *AWS CLI Command Reference*.

## batch-get-build-batches

<a name="codebuild_BatchGetBuildBatches_cli_topic"></a>

The following code example shows how to use batch-get-build-batches.

AWS CLI
To view details of builds in AWS CodeBuild.
The following batch-get-build-batches example gets information about build batches in CodeBuild with the specified IDs.

```
aws codebuild batch-get-build-batches \
    --ids {{codebuild-demo-project:a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:
