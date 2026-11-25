---
title: "CodeBuild examples using AWS CLI: retry-build-batch"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codebuild_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeBuild examples using AWS CLI: retry-build-batch."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codebuild-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codebuild-code-examples-17.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codebuild-code-examples-19.md
---

# CodeBuild examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codebuild_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeBuild examples using AWS CLI: retry-build-batch.

## retry-build-batch

<a name="codebuild_RetryBuildBatch_cli_topic"></a>

The following code example shows how to use retry-build-batch.

AWS CLI
To retry a failed batch build in AWS CodeBuild.
The following retry-build-batch example restarts the specified batch build.

```
aws codebuild retry-build-batch \
    --id {{<project-name>:<batch-ID>}}
```
Output:
