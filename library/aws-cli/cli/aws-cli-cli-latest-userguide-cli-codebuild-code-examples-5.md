---
title: "CodeBuild examples using AWS CLI: batch-get-builds (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codebuild_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeBuild examples using AWS CLI: batch-get-builds (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codebuild-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codebuild-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codebuild-code-examples-6.md
---

# CodeBuild examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codebuild_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeBuild examples using AWS CLI: batch-get-builds (cont. 2).

## batch-get-builds (cont. 2)

For more information, see [View build details in AWS CodeBuild](https://docs.aws.amazon.com/codebuild/latest/userguide/view-build-details.html) in the *AWS CodeBuild User Guide*.
+  For API details, see [BatchGetBuilds](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codebuild/batch-get-builds.html) in *AWS CLI Command Reference*.

## batch-get-projects

<a name="codebuild_BatchGetProjects_cli_topic"></a>

The following code example shows how to use batch-get-projects.

AWS CLI
To get a list of AWS CodeBuild build project names.
The following batch-get-projects example gets a list of CodeBuild build projects specified by name.

```
aws codebuild batch-get-projects \
    --names {{codebuild-demo-project}} {{codebuild-demo-project2}} {{my-other-demo-project}}
```
In the following output, the projectsNotFound array lists any build project names that were specified, but not found. The projects array lists details for each build project where information was found.
Output:
