---
title: "AWS Cloud9 examples using AWS CLI: update-environment"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloud9_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Cloud9 examples using AWS CLI: update-environment."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloud9-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloud9-code-examples-4.md
---

# AWS Cloud9 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloud9_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Cloud9 examples using AWS CLI: update-environment.

## update-environment

<a name="cloud9_UpdateEnvironment_cli_topic"></a>

The following code example shows how to use update-environment.

AWS CLI
To change the settings of an existing AWS Cloud9 development environment
The following update-environment example changes the specified settings of the specified existing AWS Cloud9 development environment.

```
aws cloud9 update-environment \
    --environment-id {{8a34f51ce1e04a08882f1e811bd706EX}} \
    --name {{my-changed-demo-env}} \
    --description {{"My changed demonstration development environment."}}
```
This command produces no output.
For more information, see [Changing environment settings in AWS Cloud9](https://docs.aws.amazon.com/cloud9/latest/user-guide/change-environment.html) in the *AWS Cloud9 User Guide*.
+  For API details, see [UpdateEnvironment](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloud9/update-environment.html) in *AWS CLI Command Reference*.
