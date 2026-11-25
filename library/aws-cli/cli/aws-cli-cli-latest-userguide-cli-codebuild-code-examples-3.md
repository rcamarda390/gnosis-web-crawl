---
title: "CodeBuild examples using AWS CLI: batch-get-build-batches (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codebuild_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeBuild examples using AWS CLI: batch-get-build-batches (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codebuild-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codebuild-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codebuild-code-examples-4.md
---

# CodeBuild examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codebuild_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeBuild examples using AWS CLI: batch-get-build-batches (cont. 2).

## batch-get-build-batches (cont. 2)

For more information, see [Run builds in batches](https://docs.aws.amazon.com/codebuild/latest/userguide/batch-build.html) in the *AWS CodeBuild User Guide*.
+  For API details, see [BatchGetBuildBatches](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codebuild/batch-get-build-batches.html) in *AWS CLI Command Reference*.

## batch-get-builds

<a name="codebuild_BatchGetBuilds_cli_topic"></a>

The following code example shows how to use batch-get-builds.

AWS CLI
To view details of builds in AWS CodeBuild.
The following batch-get-builds example gets information about builds in CodeBuild with the specified IDs.

```
aws codebuild batch-get-builds \
    --ids {{codebuild-demo-project:a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} {{codebuild-demo-project:a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:
