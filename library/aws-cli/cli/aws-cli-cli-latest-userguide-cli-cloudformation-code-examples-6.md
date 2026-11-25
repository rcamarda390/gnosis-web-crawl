---
title: "CloudFormation examples using AWS CLI: delete-generated-template"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudformation_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudFormation examples using AWS CLI: delete-generated-template."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudformation-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudformation-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudformation-code-examples-7.md
---

# CloudFormation examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudformation_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudFormation examples using AWS CLI: delete-generated-template.

## delete-generated-template

<a name="cloudformation_DeleteGeneratedTemplate_cli_topic"></a>

The following code example shows how to use delete-generated-template.

AWS CLI
To delete a generated template
The following delete-generated-template example deletes the specified template.

```
aws cloudformation delete-generated-template \
    --generated-template-name {{MyTemplate}}
```
This command produces no output.
For more information, see [Generating templates from existing resources](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/generate-IaC.html) in the *AWS CloudFormation User Guide*.
+  For API details, see [DeleteGeneratedTemplate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudformation/delete-generated-template.html) in *AWS CLI Command Reference*.

## delete-stack-instances

<a name="cloudformation_DeleteStackInstances_cli_topic"></a>

The following code example shows how to use delete-stack-instances.

AWS CLI
To delete stack instances
The following delete-stack-instances example deletes instances of a stack set in two accounts in two regions and terminates the stacks.

```
aws cloudformation delete-stack-instances \
    --stack-set-name {{my-stack-set}} \
    --accounts {{123456789012}} {{123456789111}} \
    --regions {{us-east-1}} {{us-west-1}} \
    --no-retain-stacks
```
Output:

```
{
    "OperationId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
To delete an empty stack set, use the delete-stack-set command.
For more information, see [Delete stacks from CloudFormation StackSets](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stackinstances-delete.html) in the *AWS CloudFormation User Guide*.
+  For API details, see [DeleteStackInstances](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudformation/delete-stack-instances.html) in *AWS CLI Command Reference*.

## delete-stack-set

<a name="cloudformation_DeleteStackSet_cli_topic"></a>

The following code example shows how to use delete-stack-set.

AWS CLI
To delete a stack set
The following delete-stack-set example deletes the specified empty stack set. The stack set must be empty.

```
aws cloudformation delete-stack-set \
    --stack-set-name {{my-stack-set}}
```
This command produces no output.
To delete instances from the stack set, use the delete-stack-instances command.
For more information, see [Delete CloudFormation StackSets](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-delete.html) in the *AWS CloudFormation User Guide*.
+  For API details, see [DeleteStackSet](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudformation/delete-stack-set.html) in *AWS CLI Command Reference*.

## delete-stack

<a name="cloudformation_DeleteStack_cli_topic"></a>

The following code example shows how to use delete-stack.

AWS CLI
To delete a stack
The following delete-stack example deletes the specified stack.

```
aws cloudformation delete-stack \
    --stack-name {{my-stack}}
```
This command produces no output.
For more information, see [Managing AWS resources as a single unit with CloudFormation stacks](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacks.html) in the *AWS CloudFormation User Guide*.
+  For API details, see [DeleteStack](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudformation/delete-stack.html) in *AWS CLI Command Reference*.
