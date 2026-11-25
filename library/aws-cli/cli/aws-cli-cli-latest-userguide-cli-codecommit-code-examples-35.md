---
title: "CodeCommit examples using AWS CLI: update-repository-name"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeCommit examples using AWS CLI: update-repository-name."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples-34.md
---

# CodeCommit examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeCommit examples using AWS CLI: update-repository-name.

## update-repository-name

<a name="codecommit_UpdateRepositoryName_cli_topic"></a>

The following code example shows how to use update-repository-name.

AWS CLI
To change the name of a repository
The following update-repository-name example changes the name of an AWS CodeCommit repository. Changing the name of the AWS CodeCommit repository will change the SSH and HTTPS URLs that users need to connect to the repository. Users will not be able to connect to this repository until they update their connection settings. Also, because the repository's ARN will change, changing the repository name will invalidate any IAM user policies that rely on this repository's ARN.

```
aws codecommit update-repository-name \
    --old-name {{MyDemoRepo}} \
    --new-name {{MyRenamedDemoRepo}}
```
This command produces no output.
For more information, see [Change AWS CodeCommit repository settings](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-change-repository.html) in the *AWS CodeCommit User Guide*.
+  For API details, see [UpdateRepositoryName](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/update-repository-name.html) in *AWS CLI Command Reference*.
