---
title: "Amazon SWF examples using AWS CLI: register-workflow-type"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_swf_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon SWF examples using AWS CLI: register-workflow-type."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-swf-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-swf-code-examples-6.md
---

# Amazon SWF examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_swf_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon SWF examples using AWS CLI: register-workflow-type.

## register-workflow-type

<a name="swf_RegisterWorkflowType_cli_topic"></a>

The following code example shows how to use register-workflow-type.

AWS CLI
To register a workflow type
The following register-workflow-type example registers a workflow type.

```
aws swf register-workflow-type \
    --domain {{DataFrobtzz}} \
    --name {{"MySimpleWorkflow"}} \
    --workflow-version {{"v1"}}
```
This command produces no output.
On an error (for example, if you try to register the same workflow typetwice, or specify a domain that doesn't exist) you will get a response in JSON.

```
{
    "message": "WorkflowType=[name=MySimpleWorkflow, version=v1]",
    "__type": "com.amazonaws.swf.base.model#TypeAlreadyExistsFault"
}
```
The --domain, --name and --workflow-version are required. You can also set the workflow description, timeouts, and child workflow policy.
For more information, see [Basic workflow concepts in Amazon SWF](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dg-basic.html) in the *Amazon Simple Workflow Service Developer Guide*.
+  For API details, see [RegisterWorkflowType](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/swf/register-workflow-type.html) in *AWS CLI Command Reference*.
