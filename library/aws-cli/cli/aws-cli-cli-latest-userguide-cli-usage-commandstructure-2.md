---
title: "Command structure in the AWS CLI: Examples"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-commandstructure.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Command structure in the AWS CLI: Examples."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-commandstructure.md
---

# Command structure in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-commandstructure.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Command structure in the AWS CLI: Examples.

## Examples

<a name="cli-usage-commandstructure-wait-example"></a>

AWS CloudFormation

The following [wait change-set-create-complete](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/wait/change-set-create-complete.html) command examples pauses and resumes only after it can confirm that the {{my-change-set}} change set in the {{my-stack}} stack is ready to run.

```
$ aws cloudformation wait change-set-create-complete --stack-name {{my-stack}} --change-set-name {{my-change-set}}
```

For more information on the AWS CloudFormation wait commands, see [wait](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/wait/index.html) in the *AWS CLI Command Reference*.

AWS CodeDeploy

The following [wait deployment-successful](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/wait/change-set-create-complete.html) command examples pauses until the {{d-A1B2C3111}} deployment completes successfully.

```
$ aws deploy wait deployment-successful --deployment-id {{d-A1B2C3111}}
```

For more information on the AWS CodeDeploy wait commands, see [wait](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/wait/index.html) in the *AWS CLI Command Reference*.
